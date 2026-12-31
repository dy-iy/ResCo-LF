# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负类残差簇：混合褒贬转折、高密度负词、避看模式；正类补充质量净值与推荐模式。；PrecisionSurgeon: 收紧推荐、净尾与判决短语的否定、假设及负面语境守卫，并附删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 新增否定窗口、负面尾段加权与判决短语惩罚 |
| 新增 | `lf_pos_quality_balance` | CoverageSynthesizer | 正类质量净值：尾部加权应对褒贬混合长评 |
| 新增 | `lf_neg_subtle_balance` | CoverageSynthesizer | 负类混合评论：转折加权净值区分肯定后否定 |
| 新增 | `lf_neg_density_verdict` | CoverageSynthesizer | 负类高密度强负词阈值过滤，捕获密集差评 |
| 新增 | `lf_neg_avoid_pattern` | CoverageSynthesizer | 负类避看/浪费句式，扩展推荐拒绝模式 |
