"""Post-hoc check of a single LF on fixed final scripts. Kept apart from parameter comparisons."""
from label import HERE, gr, np
from lr_model import fit_lr
from selection import CONFIGS
from summarize import save_csv
from statistics import fmean

SRC, DST, CASE, RULE = "sentube_en","YouTube","SenTube_to_YouTube","lf_channel_promotion"


def main():
    diag = HERE / "diagnostics"
    diag.mkdir(exist_ok=True)
    start, initial, rounds, actual = gr.archive("full",SRC)
    code = set(initial.values()) | {c["code"] for r in rounds for c in r["pool"] if c["code"]}
    lookup = {gr.fingerprint(c):c for c in code}
    base = {}
    exec(compile(start,"<archived initial rules>","exec"),base)
    ti,tx,_=gr.split(DST,"train")
    _,vx,vy=gr.split(DST,"valid")
    _,sx,sy=gr.split(DST,"test")
    sel=gr.read_json(HERE/"selections"/(SRC+".json"))["settings"]
    ref=gr.read_json(HERE/"results/transfer"/CASE/"metrics.json")
    assert initial[RULE] == actual[RULE]
    cols = {c:gr.cast(c,base,tx) for c in code}
    rows=[]
    with np.load(HERE/"weak_labels/transfer"/(CASE+".npz")) as w:
        assert ti==w["train_ids"].tolist()
        for s in ["default","B_6","beta_0"]:
            state={n:lookup[h] for n,h in sel[s]["final_rules"].items()}
            assert (RULE in state)==(s=="default")
            paired=state.copy()
            if RULE in state:
                del paired[RULE]
            else:
                paired[RULE]=actual[RULE]
            for action,script in [("as_selected",state),("remove" if s=="default" else "restore",paired)]:
                y=gr.majority(cols,script.values(),2)
                if action=="as_selected":
                    assert np.array_equal(y,w["train_"+s])
                    result=ref["fits"][ref["settings"][s]["fit"]]
                else:
                    result=fit_lr(tx,y,vx,vy,sx,sy,2)
                    assert result["status"]=="completed"
                    gr.write_json(diag/(s+"_"+action+".json"),result)
                rows.append(dict(setting=s,intervention=action,channel_promotion=int(RULE in script),
                                 normal=result["counts"][0],spam=result["counts"][1],
                                 changed_train_rows=int((y!=w["train_"+s]).sum()), C=result["selected_c"],
                                 valid_macro_f1_pct=100*result["valid_f1"],test_macro_f1_pct=100*result["test_f1"],
                                 test_spam_f1_pct=100*result["test_class_f1"][1]))
    save_csv("diagnostics/single_lf.csv",rows)
    detail=[r for r in gr.rows(HERE/"details.csv") if r["domain"]=="transfer"]
    loo=[]
    for s in CONFIGS:
        candidates=[r for r in detail if r["setting"]==s and r["status"]=="completed"]
        for r in candidates:
            kept=[o for o in candidates if o["case"]!=r["case"]]
            loo.append(dict(setting=s,excluded=r["case"],directions=len(kept),
                            lr_f1_pct=fmean(float(o["lr_test_f1_pct"]) for o in kept),
                            delta_vs_default_pp=fmean(float(o["delta_pp"]) for o in kept)))
    save_csv("diagnostics/leave_one_direction_out.csv",loo)


if __name__=="__main__":
    main()
