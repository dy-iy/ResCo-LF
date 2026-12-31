# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类残差与正类短评：正负语篇极性加权、否定翻转、明确否定措辞与推荐祈使；PrecisionSurgeon: 删低精度LF；褒义词LF加转折/对冲/否定守卫；短句LF给修改与删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_audience_appeal` | PrecisionSurgeon | 删除：删后涨分，精度低且覆盖小，修复易过拟合 |
| 新增 | `lf_pos_discourse_net_v3` | CoverageSynthesizer | 正类：净极性+末段加权+否定翻转，提高召回 |
| 新增 | `lf_neg_discourse_net_v3` | CoverageSynthesizer | 负类：净极性+转折后加权+否定翻转，减少误报 |
| 新增 | `lf_pos_recommend_imperative` | CoverageSynthesizer | 正类：go see/must-see/推荐祈使等强背书短语 |
| 新增 | `lf_neg_negated_merit` | MicroRepair | 增加比较级、让步转折及前文肯定/if让步守卫，避免否定优点误判 |
