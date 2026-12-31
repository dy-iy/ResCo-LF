"""Parallel execution of the original independent LF probes, scoped to a run."""
import ast
from collections import OrderedDict
from concurrent.futures import Future, ProcessPoolExecutor
from contextlib import contextmanager, ExitStack
from functools import lru_cache
from hashlib import sha256
from multiprocessing import get_context, shared_memory
from pathlib import Path
import pickle
from threading import Lock

import numpy as np


class _Rows:
    """The benchmark probe reads only len(rows) and row['text'] in order."""
    def __init__(self, texts):
        self.texts = texts

    def __len__(self):
        return len(self.texts)

    def __iter__(self):
        return ({"text": text} for text in self.texts)


@lru_cache(maxsize=4)
def _read_rows(name):
    block = shared_memory.SharedMemory(name=name)
    try:
        return _Rows(pickle.loads(block.buf))
    finally:
        block.close()


def _probe(current_code, action, target, func_code, valid, train, valid_votes):
    # The spawned interpreter loads no workflow, Snorkel or PyTorch.
    from core.compiler import _exec_single_lf
    return _exec_single_lf(current_code, action, target, func_code,
                           _read_rows(valid), _read_rows(train), valid_votes)


def _digest(node):
    return sha256(ast.dump(node, include_attributes=False).encode()).digest()


@lru_cache(maxsize=48)
def _identities(source):
    """Include the shared header and helpers, omit only other independent LFs."""
    tree = ast.parse(source)
    assignment = next(n for n in tree.body if isinstance(n, ast.Assign)
                      and any(isinstance(t, ast.Name) and t.id == "LFS" for t in n.targets))
    names = {n.id for n in assignment.value.elts}
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names}
    tree.body = [n for n in tree.body if n is not assignment and n not in funcs.values()]
    return _digest(tree), {k: _digest(v) for k, v in funcs.items()}


@contextmanager
def accelerate(tools_by_name, workers):
    """Keep all validation and selection in the benchmark, cache only LF votes."""
    if workers < 1:
        yield
        return
    from core import compiler
    original = compiler._exec_single_lf
    lock = Lock()
    columns, pending, blocks = OrderedDict(), {}, {}
    frozen = {}
    with ExitStack() as stack:
        for name, tools in tools_by_name.items():
            runner = tools["runner"]
            splits = runner.load_data(Path(name))
            for split, rows in splits.items():
                frozen[id(rows)] = (name, split, rows)
        pool = stack.enter_context(ProcessPoolExecutor(
            max_workers=workers, mp_context=get_context("spawn")))

        def shared(rows):
            # Create once per exact, already verified list. No gold labels leave
            # the parent. The block is unlinked when the experiment exits.
            key = id(rows)
            if key not in blocks:
                data = pickle.dumps(tuple(r["text"] for r in rows), protocol=5)
                block = shared_memory.SharedMemory(create=True, size=len(data))
                stack.callback(block.unlink)
                stack.callback(block.close)
                block.buf[:] = data
                blocks[key] = block
            return blocks[key].name

        def save(key, col):
            # Labels are in {-1,0,1,2,3}. Never return the cache for mutation.
            columns[key] = col.astype(np.int8)
            columns.move_to_end(key)
            while len(columns) > 1536:
                columns.popitem(last=False)

        def parallel_probe(current_code, action, target, func_code, valid_rows, train_rows, valid_votes):
            v, t = id(valid_rows), id(train_rows)
            if (v not in frozen or t not in frozen or frozen[v][0] != frozen[t][0]
                    or frozen[v][1] != "valid" or frozen[t][1] != "train"):
                return original(current_code, action, target, func_code,
                                valid_rows, train_rows, valid_votes)
            # validate_single_candidate has run in the unmodified parent compiler.
            header, _ = _identities(current_code)
            identity = (header, _digest(ast.parse(func_code).body[0]), tuple(valid_votes))
            keys = ((v, identity), (t, identity))
            with lock:
                if all(k in columns for k in keys):
                    return tuple(columns[k].astype(int) for k in keys)
                if keys not in pending:
                    pending[keys] = pool.submit(_probe, current_code, action, target, func_code,
                                                shared(valid_rows), shared(train_rows), valid_votes)
                future = pending[keys]
            try:
                result = future.result()
                with lock:
                    for key, col in zip(keys, result):
                        save(key, col)
                return result
            finally:
                with lock:
                    if pending.get(keys) is future:
                        pending.pop(keys)

        def probe(*args, **kwargs):
            try:
                return parallel_probe(*args, **kwargs)
            except Exception:
                # A worker/IPC error must never be recorded as an invalid LF.
                # The original function decides if a rule genuinely fails.
                return original(*args, **kwargs)

        def wrap(runner):
            apply = runner.apply_lfs
            # SMS exposes the allowed integer vote IDs as the keys of LABELS.
            votes = tuple(runner.VALID_VOTES if hasattr(runner, "VALID_VOTES") else runner.LABELS)

            def apply_cached(rows, lfs):
                if id(rows) not in frozen or not lfs:
                    return apply(rows, lfs)
                path = Path(lfs[0].__code__.co_filename)
                header, functions = _identities(path.read_text(encoding="utf-8-sig"))
                out = np.empty((len(rows), len(lfs)), dtype=int)
                for i, fn in enumerate(lfs):
                    key = (id(rows), (header, functions[fn.__name__], votes))
                    with lock:
                        if key in columns:
                            out[:, i] = columns[key]
                            columns.move_to_end(key)
                            continue
                        owner = key not in pending
                        if owner:
                            pending[key] = Future()
                        future = pending[key]
                    if owner:
                        try:
                            col = apply(rows, [fn])[:, 0]
                            with lock:
                                save(key, col)
                            future.set_result(col)
                        except BaseException as error:
                            future.set_exception(error)
                            raise
                        finally:
                            with lock:
                                pending.pop(key)
                    out[:, i] = future.result()
                return out

            stack.callback(setattr, runner, "apply_lfs", apply)
            runner.apply_lfs = apply_cached

        stack.callback(setattr, compiler, "_exec_single_lf", original)
        compiler._exec_single_lf = probe
        for tools in tools_by_name.values():
            wrap(tools["runner"])
        yield
