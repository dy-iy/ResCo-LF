"""Rerun the acceptance gate on frozen pools without using any test labels."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from selection import DEFAULTS, key, replay

GRID = {key("epsilon", e): e for e in (0, .005, .01, .02, .05)}
SOURCES = ("huffpost_4", "rotten_tomatoes", "tripadvisor", "Yelp", "AGnews",
           "EDOS", "SMS", "cmsb_en", "sentube_en", "YouTube", "IMDb", "Youtube_Collusion_Scam")


def main():
    out = HERE / "replay"
    out.mkdir(exist_ok=True)
    configs = {name: dict(DEFAULTS, epsilon=e) for name, e in GRID.items()}
    for src in SOURCES:
        traces = replay(src, configs, exact_gains=True)[-1]
        prior = json.loads((HERE.parent / "selections" / (src + ".json")).read_text(encoding="utf-8-sig"))
        for name, trace in traces.items():
            if name in prior["settings"]:
                plain = dict(trace, rounds=[{k: v for k, v in r.items() if k != "exact_gain"}
                                            for r in trace["rounds"]])
                if plain != prior["settings"][name]:
                    raise ValueError(f"Replay disagrees with previous results: {src}, {name}")
        data = json.dumps(dict(source=src, settings=traces), indent=2, ensure_ascii=False)
        (out / (src + ".json")).write_text(data + "\n", encoding="utf-8")
        print(src, ["".join("1" if d["accepted"] else "0" for d in t["rounds"])
                    for t in traces.values()], flush=True)


if __name__ == "__main__":
    main()
