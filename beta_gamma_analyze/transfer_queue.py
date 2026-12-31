"""Prepare expensive transfer votes in parallel with live_lr.py, with atomic handoff."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
import time
from live_lr import HERE, AGG, CASES, GRID, DEFAULT, paths, retained, simple_vote_only, transfer


def prepare(cell, key, jobs):
    from transfer.reverse.run_transfer import weak_labels
    arm, source, dest = paths(cell, key)
    version, _ = retained(cell, source)
    parent = dest.parents[1]
    if parent.resolve() != HERE / arm / 'transfer' or dest.name != key or dest.exists():
        return
    parent.mkdir(exist_ok=True)
    # Keep the same relative depth as forward/<direction> or reverse/<direction>.
    with TemporaryDirectory(prefix='votes_', dir=parent) as work, simple_vote_only(True):
        staged = Path(work) / key
        rows, gold, labels, split = transfer.target_data(key)
        runner, lfs, meta = transfer.freeze(arm, key, version, staged, labels)
        if dest.exists():
            return
        weak_labels(staged, runner, lfs, meta, rows, gold, labels, split, jobs)
        if not (staged / 'versions/v1' / AGG / 'metrics.json').is_file():
            raise ValueError(staged)
        if (staged.resolve().parent.parent != parent.resolve() or dest.resolve().parents[1] != parent.resolve()
                or (dest / meta['source_lfs']).resolve() != version / 'lfs.py'):
            raise ValueError(dest)
        dest.parent.mkdir(exist_ok=True)
        if not dest.exists():
            try:
                staged.rename(dest)
            except FileExistsError:
                return
            print('VOTED', arm, key, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('--watch', type=int, default=0)
    args = parser.parse_args()
    heavy = ('HuffPost_to_AGNews','TripAdvisor_to_Yelp','RottenTomatoes_to_IMDb',
             'Yelp_to_TripAdvisor','IMDb_to_RottenTomatoes','AGNews_to_HuffPost')
    assert set(heavy) <= set(CASES)
    while True:
        missing = 0
        ready = []
        for key in heavy:
            for cell in reversed(GRID):
                if cell == DEFAULT:
                    continue
                _, source, dest = paths(cell, key)
                if dest.exists():
                    continue
                if (source / 'retained.json').is_file():
                    ready.append((cell, key))
                else:
                    missing += 1
        if ready:
            cell, key = ready[0]
            print('VOTING', cell, key, flush=True)
            prepare(cell, key, args.jobs)
        elif args.watch and missing:
            time.sleep(args.watch)
        else:
            return


if __name__ == '__main__':
    main()
