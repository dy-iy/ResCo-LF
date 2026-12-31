"""Source-only selection of prevalidated LF edits. No fitted penalties."""

import ast
from dataclasses import dataclass
from math import lcm

import numpy as np


@dataclass(frozen=True)
class Edit:
    action: str
    name: str
    code: str | None  # None means deletion


def without_length_guard(code):
    """For archived LFs, text and t denote the full input and its normalized form.

    Only relax standalone, top-level character-length checks that abstain.
    Leave conditionals involving other evidence and all word-count checks intact.
    """
    tree = ast.parse(code)
    fn = tree.body[0]

    def is_guard(node):
        if not isinstance(node, ast.If) or node.orelse or len(node.body) != 1:
            return False
        ret = node.body[0]
        if not isinstance(ret, ast.Return) or ret.value is None:
            return False
        if ast.unparse(ret.value) not in ("-1", "ABSTAIN"):
            return False
        cond = node.test
        if not isinstance(cond, ast.Compare) or len(cond.ops) != 1:
            return False
        if not isinstance(cond.ops[0], (ast.Lt, ast.LtE, ast.Gt, ast.GtE)):
            return False
        bound = cond.comparators[0]
        return (isinstance(bound, ast.Constant) and type(bound.value) is int
                and ast.unparse(cond.left) in ("len(text)", "len(t)"))

    kept = [n for n in fn.body if not is_guard(n)]
    if not kept or len(kept) == len(fn.body):
        return None
    fn.body = kept
    return ast.unparse(tree)


def predict(counts):
    """Per-class vote counts, shape [classes, samples]. Ties abstain."""
    p = counts.argmax(axis=0)
    p[(counts == counts.max(axis=0)).sum(axis=0) != 1] = -1
    return p


def select(parent, pool, gold, column, budget=5):
    """Greedy changes on the full source dev set. Input order breaks ties.

    parent maps LF names to code. pool is an ordered sequence of trusted,
    source-supported Edit objects. column(code) returns cached dev votes.
    """
    support = np.bincount(gold)
    if not len(support) or not np.all(support):
        raise ValueError("Each source class needs a labeled development example")
    # Exact class-balanced comparison, with the same denominator for every set.
    denominator = lcm(*map(int, support))
    weights = [denominator // int(n) for n in support]
    classes = np.arange(len(support))[:, None]

    def quality(counts):
        p = predict(counts)
        net = (p == gold).astype(int) - ((p != gold) & (p >= 0))
        per_class = np.bincount(gold, weights=net)
        return sum(w * int(n) for w, n in zip(weights, per_class))

    def votes(code):
        return 0 if code is None else (column(code) == classes).astype(int)

    result = parent.copy()
    counts = sum(votes(code) for code in result.values())
    score = quality(counts)
    used = set()
    for _ in range(budget):
        chosen = None
        for edit in pool:
            if edit.name in used or (edit.action == "add") != (edit.name not in result):
                continue
            if edit.action == "delete" and len(result) <= 3:  # existing LFS contract
                continue
            trial = counts - votes(result.get(edit.name)) + votes(edit.code)
            candidate_score = quality(trial)
            if candidate_score > score:
                score = candidate_score
                chosen = edit, trial
        if chosen is None:
            break
        edit, counts = chosen
        used.add(edit.name)
        if edit.action == "delete":
            del result[edit.name]
        else:
            result[edit.name] = edit.code
    return result
