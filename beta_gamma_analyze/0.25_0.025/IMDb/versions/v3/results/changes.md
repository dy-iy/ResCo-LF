# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负面召回落后，新增3条负向(净极性/承诺失败/质疑好评)与2条正向(辩护/影响)lexicon_balance候选。；PrecisionSurgeon: 收紧推荐与结论短语的否定/后置负面守卫；净分尾部改带否定计权并扩充负面词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | PrecisionSurgeon | 删除收益为正且边界难修复，作为候选直接删除。 |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 尾部加分改为带否定计权，扩充负面词并要求尾段不反转。 |
| 新增 | `lf_neg_bal_dismiss` | CoverageSynthesizer | 负面净极性平衡：含否定检测与尾段加权，覆盖各残差簇。 |
| 新增 | `lf_pos_bal_impact` | CoverageSynthesizer | 正向净极性：强褒奖与情感/口碑短语尾段加权判正。 |
| 新增 | `lf_neg_promise_fail` | CoverageSynthesizer | 先扬后抑结构：潜力/期待短语后出现失败词则判负。 |
