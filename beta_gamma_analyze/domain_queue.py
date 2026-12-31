"""Start large in-domain LR fits while the transfer evaluator is busy."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import time

from live_lr import AGG, GRID, DEFAULT, HERE, paths, retained, source_lr


def fit_one(cell, key):
    arm, source, _ = paths(cell, key)
    version, _ = retained(cell, source)
    dest = version / AGG / 'tfidf_lr_results'
    if dest.exists():
        return
    print('SOURCE', arm, key, flush=True)
    with TemporaryDirectory(prefix='domain_', dir=HERE) as tmp:
        work = Path(tmp) / source.name / 'versions' / version.name
        (work / AGG).mkdir(parents=True)
        for name in ('lfs.py', f'{AGG}/metrics.json', f'{AGG}/weak_labels.csv'):
            shutil.copyfile(version / name, work / name)
        source_lr(work, True)
        result = work / AGG / dest.name
        if (source.resolve().parent != HERE / arm or result.resolve().parents[4] != Path(tmp).resolve()
                or dest.resolve().parents[3] != source.resolve()):
            raise ValueError(dest)
        if not dest.exists():
            try:
                result.rename(dest)
            except FileExistsError:
                return
            source_lr(version, False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--watch', type=int, default=0)
    args = parser.parse_args()
    keys = ('AGNews_to_HuffPost','IMDb_to_RottenTomatoes','Yelp_to_TripAdvisor')
    while True:
        missing = 0
        for cell in reversed(GRID):
            if cell == DEFAULT:
                continue
            for key in keys:
                _, folder, _ = paths(cell, key)
                if (folder / 'retained.json').is_file():
                    fit_one(cell, key)
                else:
                    missing += 1
        if not args.watch or not missing:
            return
        time.sleep(args.watch)


if __name__ == '__main__':
    main()
