# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补全负类中庸抱怨、转折后负面收尾、服务故障故事；正类热情回流与最高级短评，3条词典平衡候选+2条模式类候选。；PrecisionSurgeon: 保留三项高价值LF，补否定/转折与推荐对象守卫，扩展负向词收紧混合评论。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 扩展负面词并加入整体负向裁决守卫，降低混合好评误判。 |
| 新增 | `lf_neg_mild_mediocrity` | CoverageSynthesizer | 负类中庸抱怨：just ok/not impressed/overpriced弱负面净分+尾部加权 |
| 新增 | `lf_pos_warm_return_endorsement` | CoverageSynthesizer | 正类热情回流：amazing+回访/推荐/期待再来的尾部加权词典 |
| 新增 | `lf_pos_best_superlative` | CoverageSynthesizer | 正类最高级短评：the best/best…ever/favorite，带否定守护 |
| 新增 | `lf_neg_turnaround_conclusion` | CoverageSynthesizer | 负类混合评论：but/unfortunately后负面结论占优，压过前文褒扬 |
