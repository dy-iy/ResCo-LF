# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类：低灵感、工艺薄弱、未兑现承诺；正类：让步转折与比较赞赏；词典净分与语用模式互补。；PrecisionSurgeon: 三个LF均改为带否定/neither作用域与冲突守卫的收窄版；audience_appeal精度低且删除效益近乎中性，另给删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_negative_critical_pan` | PrecisionSurgeon | awful/terrible/horrible限评价谓语或影片名词语境，排除awful lot |
| 修改 | `lf_pos_lexicon_balance` | MicroRepair | 补充通用负面线索并加比较结构守卫，压低单词正面误报 |
| 新增 | `lf_neg_uninspired_lexicon` | CoverageSynthesizer | 负类：低灵感/陈腐形容词词典净分，后段与转折加权，瞄准失灵感集群 |
| 新增 | `lf_pos_comparative_praise` | CoverageSynthesizer | 正类：比较级赞赏与hard not to类间接肯定短语 |
| 新增 | `lf_neg_craft_critique` | CoverageSynthesizer | 负类：剧本表演等工艺短板正则+贬义短语，转折后有好评则弃权 |
