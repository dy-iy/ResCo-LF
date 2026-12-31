# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面未覆盖的承诺落空、平庸工艺、缺失结构与正面双重否定、转折尾部净正向；用语篇净分与结构模式补召回。；PrecisionSurgeon: 修正目标名并移除占位；正词与craft加否定/转折/对冲守卫，audience保留删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_audience_appeal` | PrecisionSurgeon | 覆盖极低且删除代价≈0，与主正词LF重复 |
| 新增 | `lf_neg_mild_derivative` | CoverageSynthesizer | 负面：平庸、派生、无生气等评价形容词，需双线索。 |
| 新增 | `lf_neg_deficit_lacks` | CoverageSynthesizer | 负面：lacks、too...、misses等缺失与贬抑结构，互补否定规则。 |
| 新增 | `lf_pos_turn_tail_balance` | CoverageSynthesizer | 正面：转折词后尾部净正向，处理先抑后扬长评。 |
| 新增 | `lf_neg_promise_unfulfilled` | CoverageSynthesizer | 负面：覆盖承诺落空、无疾而终、平庸收尾，转折尾部加权。 |
