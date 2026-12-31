# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类混合长评、服务摩擦与正类短评/尾部闭合，3条词典平衡+2条结构模式；PrecisionSurgeon: 三LF均delete_delta<0须保留：补否定/范围守卫，收紧词面统计

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 扣除被否定的正向词和负向词，并要求结尾正向 |
| 新增 | `lf_pos_short_superlative` | CoverageSynthesizer | 正类短评最高级与强肯定，无否定转折 |
| 新增 | `lf_neg_staff_friction_balance` | CoverageSynthesizer | 负类服务摩擦簇，员工态度/等待/错误订单 |
| 新增 | `lf_neg_ok_but_balance` | CoverageSynthesizer | 负类价格与“just ok”簇，否定与性价比负面 |
| 新增 | `lf_neg_contrast_tail_balance` | CoverageSynthesizer | 负类长评混合褒贬，尾部与转折后负向加权净负 |
