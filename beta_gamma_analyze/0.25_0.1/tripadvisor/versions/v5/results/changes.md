# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类：严重不满、服务账单、不推荐结论、平庸体验、转折尾部五种互补覆盖；PrecisionSurgeon: 三条LF均保留并收紧：加固否定与转折语境权重，限定否定指向住宿实体，避免过拟合。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | MicroRepair | 负词按强度加权并修正否定短语守卫，强负面时提高阈值 |
| 新增 | `lf_neg_service_billing_lex_net` | CoverageSynthesizer | 服务/账单/预订投诉净极性，强词加权，尾段加倍 |
| 新增 | `lf_neg_mediocre_underwhelming_net` | CoverageSynthesizer | 平庸/低于预期体验净极性，要求多线索净负 |
