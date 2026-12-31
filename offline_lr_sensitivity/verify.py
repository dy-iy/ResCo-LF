"""Recheck saved predictions, vote labels, C choices, and all archived four-attempt baselines."""
import hashlib
from label import cases, CONFIGS, DIRECTIONS, HERE, ROOT, SOURCES, gr, np
from sklearn.metrics import f1_score, accuracy_score


def compare_archive(kind, src, name, result, labels, pred):
    base = gr.version_dir("full", src)
    version = "v1"
    for i in range(2,6):
        d = gr.read_json(base / f"v{i}/results/decision.json")
        assert d["parent_version"] == version
        if d["accepted"]:
            version = f"v{i}"
    folder = base/version
    if kind == "transfer":
        cfg = gr.read_json(DIRECTIONS[src][1]/"config.json")
        assert cfg["source_version"] == version and cfg["source_dataset"] == src
        folder = DIRECTIONS[src][1]/"versions/v1"
    ref = folder / "simple_vote/tfidf_lr_results"
    old = gr.read_json(ref / "metrics.json")
    order = old["config"]["class_order"]
    ids = {x:i for i,x in enumerate(order)}
    ids["abstain"] = -1
    ours = result["fits"]["default"]
    assert ours["selected_c"] == old["config"]["logistic_regression"]["C"]
    assert sum(ours["counts"]) == old["train"]["used"]
    for split in ("valid","test"):
        for key,value in [("macro_f1",ours[split+"_f1"]), ("accuracy",ours[split+"_accuracy"])]:
            assert abs(old[split][key]-value)<1e-12, (name,split,key,old[split][key],value)
        rows = list(gr.rows(ref / (split+"_predictions.csv")))
        assert [r["id"] for r in rows] == pred[split+"_ids"].tolist()
        assert np.array_equal([ids[r["gold"]] for r in rows], pred[split+"_gold"])
        assert np.array_equal([ids[r["prediction"]] for r in rows], pred[split+"_default"])
    j = 0
    train_ids, train_y = labels["train_ids"], labels["train_default"]
    for row in gr.rows(ref.parent / "weak_labels.csv"):
        if row["split"] == "train":
            assert train_ids[j] == row["id"] and ids[row["weak_label"]] == train_y[j], (name,j)
            j += 1
    assert j == len(train_ids)
    return version


def check_case(src, kind, name, archive):
    loc = HERE/"results"/kind/name
    run = gr.read_json(loc/"metrics.json")
    assert set(run["settings"]) == set(CONFIGS) and run["source"]==src
    k = run["k"]
    with np.load(loc/"predictions.npz",allow_pickle=False) as pred, np.load(
            HERE/"weak_labels"/kind/(name+".npz"),allow_pickle=False) as labels:
        version = compare_archive(kind,src,name,run,labels,pred)
        assert np.array_equal(labels["test_ids"], pred["test_ids"])
        test_gold = pred["test_gold"]
        valid_gold = pred["valid_gold"]
        for setting,spec in run["settings"].items():
            weak_y = labels["test_"+setting]
            assert abs(f1_score(test_gold, weak_y, labels=list(range(k)), average="macro")-spec["weak"]["f1"])<1e-12
            assert abs((weak_y>=0).mean()-spec["weak"]["coverage"])<1e-12
            y = labels["train_"+setting]
            fit = run["fits"][spec["fit"]]
            assert fit["train_y_sha256"] == hashlib.sha256(y.tobytes()).hexdigest()
            assert np.array_equal(y,labels["train_"+spec["fit"]])
            assert fit["counts"] == np.bincount(y[y>=0],minlength=k).tolist()
        for setting,fit in run["fits"].items():
            if 0 in fit["counts"]:
                assert fit["status"]=="skipped_missing_class" and fit["test_f1"] is None
                continue
            assert fit["status"]=="completed"
            assert [v["C"] for v in fit["tuning"]] == [0.1,1.,10.]
            chosen = max(fit["tuning"],key=lambda t:t["selection_score"])
            assert fit["selected_c"] == chosen["C"]
            for split,gold in (("valid",valid_gold),("test",test_gold)):
                yhat = pred[split+"_"+setting]
                assert abs(accuracy_score(gold,yhat)-fit[split+"_accuracy"])<1e-12
                assert abs(f1_score(gold,yhat,average="macro")-fit[split+"_f1"])<1e-12
            val = f1_score(valid_gold,pred["valid_"+setting],average="binary" if k==2 else "macro")
            assert abs(chosen["selection_score"]-val)<1e-12
    if kind == "transfer":
        prior = archive[src]["final"]
        for our,old in [("default","all"), ("beta_0","no_std"), ("beta_0.125","half_std"),
                        ("beta_0.5","double_std"), ("gamma_0","no_conflict"),
                        ("gamma_0.025","half_conflict"), ("gamma_0.1","double_conflict")]:
            assert run["settings"][our]["weak"]==prior[old][run["dataset"]]
    missing = [s for s,c in run["settings"].items() if run["fits"][c["fit"]]["status"]!="completed"]
    return dict(domain=kind,case=name,source_version=version,reference_match=True,
                settings=len(CONFIGS), unique_fits=sum(f["status"]=="completed" for f in run["fits"].values()),
                missing_class=missing, train_rows=run["train_size"], test_rows=run["test_size"])


if __name__ == "__main__":
    archive={x["source"]:x for x in gr.read_json(ROOT/"ablations/guard_replay.json")["sources"]
             if x["arm"]=="full"}
    entries=[]
    for src in SOURCES:
        for kind, dataset, name in cases(src):
            entries.append(check_case(src, kind, name,archive))
            print("Checked",kind,name,flush=True)
    gr.write_json(HERE/"verification.json",entries)
    print(len(entries),"baselines matched,",sum(e["unique_fits"] for e in entries),"distinct LR searches")
