"""One paired-first-round run of the original ResCo-LF workflow. Default is read-only."""
import argparse
from concurrent.futures import Future, ThreadPoolExecutor, as_completed
from contextlib import nullcontext
from contextvars import ContextVar
from dataclasses import dataclass, asdict
from datetime import datetime
from functools import wraps
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
from threading import Lock, Semaphore
import traceback
from uuid import uuid4

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(REPO / 'benchmark'), str(REPO)]
for key in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[key] = '1'
SUPPLEMENT = ('SMS', 'Youtube_Collusion_Scam')
ORIGINAL = ('YouTube', 'IMDb', 'Yelp', 'AGnews', 'EDOS') + SUPPLEMENT
EXTRA = ('sentube_en', 'rotten_tomatoes', 'tripadvisor', 'huffpost_4', 'cmsb_en')
NAMES = ('YouTube', 'IMDb', 'cmsb_en', 'AGnews', 'sentube_en', 'Yelp',
         'EDOS', 'tripadvisor', 'huffpost_4', 'rotten_tomatoes')
PAIRS = {f'{b}_{g}': (b, g) for b in (0.125, 0.25, 0.5)
         for g in (0.025, 0.05, 0.1) if (b, g) != (0.25, 0.05)}
FIT = Lock()
HEAVY_IO = Semaphore(1)
PARAMS = ContextVar('compiler_weights')  # no fallback to defaults


def archive(name):
    if name not in NAMES + SUPPLEMENT:
        raise ValueError(name)
    return REPO / ('benchmark' if name in ORIGINAL else 'more_data_benchmark') / name


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def write(path, obj):
    p = path.with_suffix('.writing')
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    p.replace(path)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def prep(names, groups):
    for group in groups:
        b, g = PAIRS[group]
        out = ROOT / group
        out.mkdir(exist_ok=True)
        meta = dict(beta_std=b, gamma_conflict=g, rounds=4, shared='versions/v2/results/specialist_candidates.json',
                    model=os.environ['DEEPSEEK_MODEL'], live_rounds=[2, 3, 4])
        if (out / 'config.json').exists():
            if read(out / 'config.json') != meta:
                raise ValueError(f'Configuration changed: {group}')
        else:
            write(out / 'config.json', meta)
        for name in names:
            target = out / name / 'versions/v1/lfs.py'
            target.parent.mkdir(parents=True, exist_ok=True)
            src = archive(name) / 'versions/v1/lfs.py'
            if not target.exists():
                shutil.copyfile(src, target)
            if digest(src) != digest(target):
                raise ValueError(f'Initial rules changed: {target}')


def serial_fit(fn):
    @wraps(fn)
    def fit(*args, **kwargs):
        with FIT:
            return fn(*args, **kwargs)
    return fit


def same_start(fn):
    """Reuse deterministic evaluations only for byte-identical v1 or v2 in one dataset.
    The entire first selection, compilation and acceptance still run in every arm.
    No v3+ candidates, responses, scores or evaluations are shared.
    """
    lock, starts = Lock(), {}

    def run(folder, version):
        if version not in ('v1', 'v2'):
            return fn(folder, version)
        target = folder / 'versions' / version
        key = (version, digest(target / 'lfs.py'))
        with lock:
            owner = key not in starts
            result = starts.setdefault(key, Future())
        if owner:
            try:
                result.set_result((target, fn(folder, version)))
            except BaseException as err:
                result.set_exception(err)
                raise
        source, evaluated = result.result()
        if source != target:
            files = ['results/lf_quality.csv', 'results/lf_votes.csv', 'Snorkel/snorkel_model.pkl']
            for agg in ('Snorkel', 'simple_vote'):
                files.extend(f'{agg}/{f}' for f in ('metrics.json', 'report.md', 'weak_labels.csv'))
            for f in files:
                (target / f).parent.mkdir(exist_ok=True)
                shutil.copyfile(source / f, target / f)
        return evaluated
    return run


def shared_or_live(state):
    if state['round_index'] != 1:
        return original_synthesize(state)
    folder = state['folder']
    src = archive(folder.name) / 'versions/v2/results'
    dst = folder / 'versions/v2/results'
    pool = src / 'specialist_candidates.json'
    data = read(pool)
    if not data['candidates'] or data['errors'] or read(src / 'decision.json')['micro_repair_used']:
        raise ValueError('Unexpected archived first-round pool')
    for f in [pool, *src.glob('*_raw.txt')]:
        shutil.copyfile(f, dst / f.name)
    write(dst / 'shared.json', dict(source=str(pool.relative_to(REPO)), sha256=digest(pool),
                                  initial_rules_sha256=digest(folder / 'versions/v1/lfs.py'),
                                  original_run=read(src / 'decision.json')['run_id']))
    return dict(raw_candidates=data['candidates'], specialist_summaries=data['summaries'],
                specialist_errors=data['errors'])


def compile_weighted(state):
    cfg = state['settings']
    token = PARAMS.set((cfg.beta_std, cfg.gamma_conflict))
    try:
        result = original_compile(state)
    finally:
        PARAMS.reset(token)
    report = result['compile_out']['report']
    report.update(beta_std=cfg.beta_std, gamma_conflict=cfg.gamma_conflict)
    if state['round_index'] == 1:
        trace = REPO / 'beta_gamma_heatmap/traces' / (state['folder'].name + '.json')
        ref = read(trace)[f'b{cfg.beta_std}_g{cfg.gamma_conflict}']['rounds'][0]
        selected = [x['candidate_id'] for x in result['compile_out']['selected']]
        if (selected != ref['selected'] or abs(result['compile_out']['delta_q'] - ref['delta_q']) > 1e-10
                or result['route_status'] != 'finalize'):
            raise ValueError(f'First-round mismatch for {state["folder"]}: {selected}')
    return result


def persist(state):
    folder = state['folder']
    # The original impact audit materializes several copies of each CSV.
    with HEAVY_IO if folder.name in ('IMDb', 'AGnews', 'Yelp', 'tripadvisor') else nullcontext():
        delta = original_persist(state)
    v = state['next_version']
    decision = read(folder / 'versions' / v / 'results/decision.json')
    print('DECISION', folder.parent.name, folder.name, v, decision['accepted'], flush=True)
    return delta


def install(workflow, compiler):
    global original_compile, original_synthesize, original_persist
    original_compile = workflow.compile_candidates_node
    original_synthesize = workflow.synthesize_specialists_node
    original_persist = workflow.persist_iteration_node
    base = compiler.StabilityScorer

    class WeightedScorer(base):
        def __init__(self, *args, **kwargs):
            beta, gamma = PARAMS.get()
            super().__init__(*args, beta_std=beta, gamma_conflict=gamma, **kwargs)
            if (self.beta_std, self.gamma_conflict) != (beta, gamma):
                raise ValueError('Overfit guard disabled')

    compiler.StabilityScorer = WeightedScorer
    workflow.compile_candidates_node = compile_weighted
    workflow.synthesize_specialists_node = shared_or_live
    workflow.persist_iteration_node = persist


def history(folder, cfg):
    version, rejected, decisions = 'v1', [], []
    for i in range(1, 5):
        nxt = f'v{i+1}'
        results = folder / 'versions' / nxt / 'results'
        if not (results / 'decision.json').is_file():
            continue
        d = read(results / 'decision.json')
        if (i != len(decisions)+1 or d['round'] != i or d['parent_version'] != version
                or d['candidate_version'] != nxt or d['config'] != asdict(cfg)
                or d['aggregator'] != 'simple_vote' or d['split'] != 'valid'):
            raise ValueError(f'Unexpected version chain: {results}')
        decisions.append(d)
        if d['accepted']:
            version, rejected = nxt, []
        else:
            ops = read(results / 'analysis.json')['operations']
            rejected.append(dict(version=nxt, delta_q=d['delta_q'], targets=[op['target'] for op in ops],
                                 note=f"编译选中 {d['compiled_selected']} 项但 ΔQ={d['delta_q']:+.4f} 未超门槛 {d['epsilon']}"))
    return version, rejected, decisions


def run_one(group, name, graph, config, tools):
    folder = ROOT / group / name
    b, g = PAIRS[group]
    baseline = read(archive(name) / 'versions/v2/results/decision.json')
    cfg = config(**baseline['config'], beta_std=b, gamma_conflict=g)
    version, rejected, decisions = history(folder, cfg)
    if len(decisions) < 4 and len(rejected) < cfg.rejection_patience:
        run_id = datetime.now().strftime('%Y%m%d-%H%M%S') + '-' + uuid4().hex[:8]
        interrupted = folder / 'versions' / f'v{len(decisions)+2}'
        if interrupted.exists():
            if interrupted.resolve().parent != folder.resolve() / 'versions' or interrupted.is_symlink():
                raise ValueError(interrupted)
            # Preserve diagnostics and token rows before the original prepare node.
            interrupted.rename(folder / f'interrupted_{interrupted.name}_{run_id}')
        print('START', group, name, version, len(decisions), flush=True)
        timing = tools['records'].WorkflowTiming(folder, run_id, version)
        state = dict(folder=folder, tools=tools, settings=cfg, run_id=run_id, timing=timing,
                     rounds=4, round_index=len(decisions), current_version=version, rejected_candidates=rejected)
        status = '失败'
        try:
            graph.invoke(state, {'recursion_limit': 58})
            status = '完成'
        finally:
            timing.finish_run(status)
        version, rejected, decisions = history(folder, cfg)
    if len(decisions) != 4 and len(rejected) < cfg.rejection_patience:
        raise ValueError(f'Incomplete {folder}')
    retained = dict(dataset=name, version=version, attempts=len(decisions),
                    accepted=sum(x['accepted'] for x in decisions), model=os.environ['DEEPSEEK_MODEL'],
                    beta_std=b, gamma_conflict=g)
    write(folder / 'retained.json', retained)
    print('DONE', group, name, version, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--groups', nargs='+', choices=PAIRS, default=list(PAIRS))
    # Preserve the original paired study unless extra in-domain tasks are requested.
    parser.add_argument('--datasets', nargs='+', choices=NAMES + SUPPLEMENT, default=NAMES)
    parser.add_argument('--jobs', type=int, default=12)
    parser.add_argument('--workers', type=int, default=0)
    parser.add_argument('--prepare', action='store_true', help='Create group folders only')
    args = parser.parse_args()
    groups, names = list(dict.fromkeys(args.groups)), list(dict.fromkeys(args.datasets))
    from core import llm
    llm.check_config(ROOT)
    prep(names, groups)
    if args.prepare:
        return
    pending = [(group, name) for group in groups for name in names
               if not (ROOT / group / name / 'retained.json').is_file()]
    if not pending:
        return
    from core import workflow, compiler
    from more_data_benchmark.datasets import stage_splits

    @dataclass(frozen=True)
    class Config(workflow.ResCoConfig):
        beta_std: float = 0.25
        gamma_conflict: float = 0.05

    install(workflow, compiler)
    graph = workflow.build_workflow()
    failures, datasets = [], {}
    with TemporaryDirectory(prefix='resco_grid_') as temp:
        data = Path(temp)
        os.environ['RESCO_DATA_ROOT'] = temp
        for name in dict.fromkeys(n for _, n in pending):
            if name in EXTRA:
                stage_splits(name, data, archive_root=ROOT / groups[0])
                for group in groups[1:]:
                    shutil.copyfile(data / name / 'split.json', ROOT / group / name / 'split.json')
            else:
                shutil.copytree(REPO / 'data' / name, data / name)
            t = workflow.load_dataset_tools(archive(name))
            if t['task'].DATASET != name:
                raise ValueError(name)
            runner = t['runner']
            splits = runner.load_data(ROOT / groups[0] / name)
            runner.load_data = lambda folder, fixed=splits: fixed
            runner.snorkel_aggregate = serial_fit(runner.snorkel_aggregate)
            runner.run_version = same_start(runner.run_version)
            datasets[name] = t
        acceleration = nullcontext()
        if args.workers:
            from vote_workers import accelerate
            acceleration = accelerate(datasets, args.workers)
        with acceleration, ThreadPoolExecutor(max_workers=args.jobs) as pool:
            jobs = {pool.submit(run_one, group, name, graph, Config, datasets[name]): (group, name)
                    for group, name in pending}
            for future in as_completed(jobs):
                if future.cancelled():
                    continue
                try:
                    future.result()
                except Exception as exc:
                    group, name = jobs[future]
                    failures.append((group, name))
                    print('FAILED', group, name, type(exc).__name__, str(exc), flush=True)
                    with (ROOT / group / name / 'failures.log').open('a', encoding='utf-8') as f:
                        traceback.print_exception(exc, file=f)
                    if isinstance(exc, llm.LLMAPIError) and ('HTTP 40' in str(exc) or 'ConnectionError' in str(exc)):
                        for job in jobs:
                            job.cancel()
    if failures:
        raise SystemExit(f'Incomplete: {failures}')


if __name__ == '__main__':
    main()
