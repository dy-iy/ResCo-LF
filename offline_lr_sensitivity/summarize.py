"""Write tidy per-setting results and fixed-denominator comparisons. Percent scale for all *_pct metrics."""
from label import CONFIGS, HERE, ROOT, DIRECTIONS, gr, cases
from selection import GRID, key
import csv
from statistics import fmean, median

BASE = ("SMS", "YouTube", "IMDb", "Yelp", "AGnews", "EDOS", "Youtube_Collusion_Scam")
PAIRS = [d for s in BASE[1:] for d in (s, DIRECTIONS[s][0])]


def save_csv(name, data):
    with (HERE / name).open("w", encoding="utf-8-sig", newline="") as f:
        out = csv.DictWriter(f, fieldnames=data[0])
        out.writeheader()
        out.writerows(data)


def details():
    rows = []
    for src in ["SMS", *PAIRS]:
        decisions = gr.read_json(HERE/"selections"/(src+".json"))["settings"]
        for kind,data,name in cases(src):
            run = gr.read_json(HERE/"results"/kind/name/"metrics.json")
            for setting, cfg in CONFIGS.items():
                assert decisions[setting]["config"] == cfg
                rounds = decisions[setting]["rounds"]
                selection = run["settings"][setting]
                fitid = selection["fit"]
                model = run["fits"][fitid]
                y = selection["weak"]
                done = model["status"] == "completed"
                ab = run["train_size"]-sum(model["counts"])
                rows.append(dict(domain=kind, case=name, source=src, dataset=data,
                                 setting=setting, **{**cfg, "B":cfg["B"] if cfg["B"] else "uncapped"},
                                 train_total=run["train_size"], train_labeled=run["train_size"]-ab,
                                 train_counts="/".join(map(str, model["counts"])),
                                 train_coverage_pct=100*(1-ab/run["train_size"]),
                                 weak_f1_pct=100*y["f1"], weak_coverage_pct=100*y["coverage"],
                                 status=model["status"], selected_c=model["selected_c"],
                                 lr_valid_f1_pct=100*model["valid_f1"] if done else None,
                                 lr_test_f1_pct=100*model["test_f1"] if done else None,
                                 lr_test_acc_pct=100*model["test_accuracy"] if done else None,
                                 delta_pp=100*(model["test_f1"]-run["fits"]["default"]["test_f1"]) if done else None,
                                 train_changed=int(fitid!="default"), fit_key=fitid,
                                 accepted=sum(r["accepted"] for r in rounds),
                                 edits=sum(len(r["selected"]) for r in rounds if r["accepted"]),
                                 skipped=sum(len(r["skipped"]) for r in rounds),
                                 changed_parents=sum(r["parent_changed"] for r in rounds)))
    return rows


def aggregate(rows):
    records = {(r["domain"],r["source"],r["setting"]):r for r in rows}
    table=[]
    for field,values in GRID.items():
        order = [key(field,v) for v in values]
        common = [s for s in PAIRS if all(records["transfer",s,c]["status"]=="completed" for c in order)]
        for val, setting in zip(values,order):
            def values_for(domain,srcs,measure="lr_test_f1_pct"):
                return [records[domain,s,setting][measure] for s in srcs]
            deltas=values_for("transfer",common,"delta_pp")
            all_scores=values_for("transfer",PAIRS)
            valid=[v for v in all_scores if v is not None]
            table.append(dict(parameter=field, value="uncapped" if val is None else val, setting=setting,
                              source7_lr_pct=fmean(values_for("source",BASE)),
                              source7_weak_pct=fmean(values_for("source",BASE,"weak_f1_pct")),
                              source12_lr_pct=fmean(values_for("source",PAIRS)),
                              source_paired_lr_pct=fmean(values_for("source",common)),
                              transfer_weak12_pct=fmean(values_for("transfer",PAIRS,"weak_f1_pct")),
                              transfer_train_coverage12_pct=fmean(values_for("transfer",PAIRS,"train_coverage_pct")),
                              valid_n=len(valid), transfer_lr_available_pct=fmean(valid),
                              common_n=len(common), transfer_lr_common_pct=fmean(values_for("transfer",common)),
                              transfer_acc_common_pct=fmean(values_for("transfer",common,"lr_test_acc_pct")),
                              delta_common_pp=fmean(deltas), median_delta_common_pp=median(deltas),
                              wins=sum(v>1e-9 for v in deltas), ties=sum(abs(v)<=1e-9 for v in deltas),
                              losses=sum(v< -1e-9 for v in deltas),
                              train_changed12=sum(values_for("transfer",PAIRS,"train_changed")),
                              excluded_common="/".join(records["transfer",s,setting]["case"] for s in PAIRS if s not in common)))
    return table


def matrix(rows, domain):
    data = [r for r in rows if r["domain"]==domain]
    index = {r["case"]:dict(case=r["case"]) for r in data}
    for r in data:
        f = r["lr_test_f1_pct"]
        index[r["case"]][r["setting"]] = round(f,5) if f is not None else None
    return list(index.values())


def endpoint_comparison(rows):
    """Keep the original, variable-budget endpoints separate from the uniform replay."""
    for r in rows:
        if r["setting"] != "default":
            continue
        src = r["source"]
        base = gr.version_dir("full", src)
        paths = sorted(base.glob("v*/results/decision.json"), key=lambda p:int(p.parents[1].name[1:]))
        final = [p.parents[1] for p in paths if gr.read_json(p)["accepted"]][-1]
        loc = final
        if r["domain"] == "transfer":
            ref = DIRECTIONS[src][1]
            previous = ROOT / "transfer" / ref.parent.name / ref.name
            cfg = gr.read_json(previous/"config.json")
            assert cfg["source_version"] == final.name and cfg["target_dataset"] == r["dataset"]
            loc = previous / "versions" / cfg["transfer_version"]
        metrics = loc / "simple_vote/tfidf_lr_results/metrics.json"
        end = gr.read_json(metrics)["test"]["macro_f1"] * 100
        yield dict(domain=r["domain"], case=r["case"], source=src, attempts=len(paths),
                   final_source_version=final.name, four_lr_pct=r["lr_test_f1_pct"],
                   archived_endpoint_lr_pct=end, delta_pp=end-r["lr_test_f1_pct"],
                   reference=metrics.relative_to(ROOT).as_posix())


if __name__=="__main__":
    data=details()
    save_csv("details.csv",data)
    for domain in ("transfer","source"):
        save_csv(domain+"_lr.csv",matrix(data,domain))
    table=aggregate(data)
    save_csv("summary.csv",table)
    save_csv("reference_endpoints.csv",list(endpoint_comparison(data)))
    for r in table:
        print(r["parameter"], r["value"], *(round(r[k],4) for k in (
            "source7_lr_pct","source12_lr_pct","transfer_weak12_pct","transfer_lr_common_pct",
            "delta_common_pp","wins","ties","losses","train_changed12")))
