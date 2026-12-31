"""Verify the archived control and every completed branch without calling the model."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
import json
from math import isclose
from statistics import fmean
from run import ROOT, REPO, PAIRS, NAMES, archive, read, write, digest


def require(ok, item):
    if not ok:
        raise ValueError(f'Grid audit failed: {item}')


def quality(path):
    c = read(path / 'simple_vote/metrics.json')['valid']['confusion']
    return sum(Fraction(row[label] - sum(row[y] for y in c if y != label), sum(row.values()))
               for label, row in c.items()) / len(c)


def verify_control(name, traces):
    current = 'v1'
    for i, step in enumerate(traces['b0.25_g0.05']['rounds'], 2):
        base = archive(name) / f'versions/v{i}/results'
        d = read(base / 'decision.json')
        report = read(base / 'compile_report.json')
        selected = {c['candidate_id'] for c in report['candidates'] if c['selected']}
        require(d['parent_version'] == current and step['accepted'] == d['accepted']
                and set(step['selected']) == selected and abs(step['delta_q']-d['delta_q']) < 1e-10, base)
        if d['accepted']:
            current = f'v{i}'
    return current


def verify_scores(rows):
    """Recompute the reported test numbers from the row-level LR predictions."""
    gold_by_case = {}
    scores = {}
    for row in rows:
        metrics = ROOT / row['metrics']
        pred = metrics.parent / 'test_predictions.csv'
        require(row['status']=='completed', metrics)
        actual, inferred, hits, gold = Counter(), Counter(), Counter(), {}
        with pred.open(encoding='utf-8-sig', newline='') as stream:
            for item in csv.DictReader(stream):
                y, p = item['gold'], item['prediction']
                require(item['id'] not in gold, pred)
                gold[item['id']] = y
                actual[y] += 1
                inferred[p] += 1
                if y == p:
                    hits[y] += 1
        case = (row['domain'], row['case'])
        require(gold == gold_by_case.setdefault(case, gold) and set(inferred)<=set(actual)
                and len(gold)==read(metrics)['test']['n_samples'], pred)
        f1 = 100*fmean(2*hits[k]/(actual[k]+inferred[k]) for k in actual)
        require(abs(f1-float(row['lr_f1_pct'])) < 1e-9 and
                abs(100*sum(hits.values())/len(gold)-float(row['accuracy_pct'])) < 1e-9, pred)
        scores.setdefault((row['beta'],row['gamma'],row['domain']), []).append(f1)
    with (ROOT/'grid.csv').open(encoding='utf-8-sig',newline='') as stream:
        grid = list(csv.DictReader(stream))
    require(len(grid)==9 and len(gold_by_case)==20 and len(scores)==18, 'grid')
    for row in grid:
        for kind in ('source','transfer'):
            values = scores[row['beta'],row['gamma'],kind]
            require(len(values)==10 and abs(fmean(values)-float(row[kind+'_lr_pct'])) < 1e-9, row)
    return len(rows)


def verify_branch(group, name, traces):
    b, g = PAIRS[group]
    base = archive(name)
    folder = ROOT / group / name
    versions = folder / 'versions'
    first = 'versions/v2/results'
    require(digest(base / 'versions/v1/lfs.py') == digest(versions / 'v1/lfs.py'), folder)
    for f in ('specialist_candidates.json', 'distilled_evidence.json'):
        require(read(base / first / f) == read(folder / first / f), folder / first / f)
    require(digest(base / first / 'specialist_candidates.json') ==
            read(folder / first / 'shared.json')['sha256'] ==
            digest(folder / first / 'specialist_candidates.json'), folder)
    with (folder / 'tokens.csv').open(encoding='utf-8-sig', newline='') as stream:
        tokens = list(csv.DictReader(stream))
    require(all(t['版本'] in ('v3','v4','v5') for t in tokens), folder / 'tokens.csv')
    current, logs = 'v1', []
    for i in range(2, 6):
        version = f'v{i}'
        path = versions / version
        res = path / 'results'
        report, d = read(res / 'compile_report.json'), read(res / 'decision.json')
        cfg = read(base / f'versions/{version}/results/decision.json')['config']
        cfg.update(beta_std=b, gamma_conflict=g)
        old, new = quality(versions / current), quality(path)
        require(d['config'] == cfg and d['round'] == i-1 and d['parent_version'] == current
                and d['candidate_version'] == version and d['aggregator'] == 'simple_vote'
                and d['split'] == 'valid' and d['epsilon'] == cfg['acceptance_epsilon']
                and d['accepted'] == (new-old > Fraction(str(d['epsilon'])))
                and d['parent_q'] == float(old) and d['candidate_q'] == float(new)
                and d['delta_q'] == float(new-old), res / 'decision.json')
        metrics = read(path / 'simple_vote/metrics.json')
        require(metrics['data_split'] == read(base / 'versions/v1/simple_vote/metrics.json')['data_split'], path)
        conflict = metrics['train']['conflict_rate']
        expected = float(new)-b*report['fold_std']-g*conflict
        # Both the fold SD and the objective in the original report have 6 decimal places.
        require((report['beta_std'],report['gamma_conflict']) == (b,g)
                and abs(report['compiled_q']-float(new)) <= .00000051
                and abs(report['train_conflict']-conflict) <= .00000501
                and isclose(expected,report['compiled_obj'],rel_tol=0,abs_tol=.00000076), res)
        selected = {c['candidate_id'] for c in report['candidates'] if c['selected']}
        require(0 < len(selected) == d['compiled_selected'] <= cfg['max_lf_changes'], res)
        live = [t for t in tokens if t['版本']==version and t['运行批次']==d['run_id']]
        stages = [t['阶段'] for t in live]
        evidence = read(res / 'distilled_evidence.json')
        pool = read(res / 'specialist_candidates.json')
        payload = {k:evidence[k] for k in ('trigger_surgeon','synthesizer_payload','surgeon_payload')}
        canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True).encode('utf-8')
        require(abs(evidence['parent_q']-float(old)) < .000006, res)
        if i == 2:
            step = traces[f'b{b}_g{g}']['rounds'][0]
            require(not live and set(step['selected']) == selected and d['accepted']==step['accepted'], res)
        else:
            require('CoverageSynthesizer' in stages and
                    ('PrecisionSurgeon' in stages)==evidence['trigger_surgeon'] and
                    ('MicroRepair' in stages)==d['micro_repair_used'], res)
            require((res / 'coverage_synthesizer_raw.txt').exists() or
                    (res / 'coverage_synthesizer_repair_raw.txt').exists(), res)
        logs.append(dict(beta=b,gamma=g,dataset=name,round=i-1,parent=current,candidate=version,
                         accepted=d['accepted'],delta_q=d['delta_q'],selected=len(selected),
                         candidates=len(pool['candidates']),invalid=report['n_raw_invalid'],
                         filtered=report['n_overfit_filtered'],agent_errors=len(pool['errors']),
                         micro_repair=d['micro_repair_used'],live_calls=len(live),
                         tokens=sum(int(t['总Token']) for t in live),run_id=d['run_id'],
                         origin='shared' if i==2 else 'live',evidence_sha256=sha256(canonical).hexdigest(),
                         pool_sha256=digest(res / 'specialist_candidates.json'),
                         lf_sha256=digest(path / 'lfs.py')))
        if d['accepted']:
            current = version
    require(read(folder / 'retained.json')['version'] == current, folder)
    return logs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--partial', action='store_true', help='check only finished runs without publishing')
    args = parser.parse_args()
    records, control, stages = [], {}, Counter()
    for name in NAMES:
        traces = read(REPO / 'beta_gamma_heatmap/traces' / f'{name}.json')
        control[name] = verify_control(name, traces)
        for group in PAIRS:
            folder = ROOT / group / name
            if args.partial and not (folder / 'retained.json').is_file():
                continue
            records.extend(verify_branch(group, name, traces))
            with (folder / 'tokens.csv').open(encoding='utf-8-sig') as stream:
                stages.update(t['阶段'] for t in csv.DictReader(stream))
    summary = dict(control=control, completed=len(records)//4, rounds=len(records),
                   shared=sum(r['origin']=='shared' for r in records), live=sum(r['origin']=='live' for r in records),
                   accepted=sum(r['accepted'] for r in records), calls=sum(r['live_calls'] for r in records),
                   tokens=sum(r['tokens'] for r in records), stages=dict(stages),
                   expert_errors=sum(r['agent_errors'] for r in records))
    print(summary)
    if not args.partial:
        require(len(records)==320 and summary['live']==240, summary)
        with (ROOT / 'rounds.csv').open('w', encoding='utf-8-sig', newline='') as f:
            out = csv.DictWriter(f, fieldnames=records[0])
            out.writeheader()
            out.writerows(records)
        with (ROOT / 'by_case.csv').open(encoding='utf-8-sig', newline='') as f:
            all_rows = list(csv.DictReader(f))
        require(len(all_rows)==180, 'by_case.csv')
        summary['lr_scores_checked'] = verify_scores(all_rows)
        for group,(b,g) in PAIRS.items():
            rows = [r for r in all_rows if (float(r['beta']),float(r['gamma']))==(b,g)]
            require(len(rows)==20 and set(r['source'] for r in rows)==set(NAMES), group)
            for r in rows:
                r['metrics'] = (ROOT/r['metrics']).relative_to(ROOT/group).as_posix()
            with (ROOT / group / 'scores.csv').open('w', encoding='utf-8-sig', newline='') as f:
                out = csv.DictWriter(f, fieldnames=rows[0])
                out.writeheader()
                out.writerows(rows)
        write(ROOT / 'audit.json', summary)


if __name__ == '__main__':
    main()
