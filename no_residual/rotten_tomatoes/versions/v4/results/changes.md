# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类补讽刺、失败框定与尾段负词；正类补曲言肯定与表演盛赞；PrecisionSurgeon: 修复受众吸引与正向措辞边界，删除低效受众LF并保留高价值正向LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_audience_appeal` | PrecisionSurgeon | 补转折、否定、比较级与对象混淆守卫，收紧过宽触发 |
| 修改 | `lf_pos_lexicon_balance` | PrecisionSurgeon | 收紧比较级、贬损短语与否定存在句，并补负面词 |
| 修改 | `lf_new_pos_praise_tail` | PrecisionSurgeon | 修复轻度、条件、too-to、连字符及并列表述误计 |
| 新增 | `lf_new_neg_sarcasm_mock` | CoverageSynthesizer | 负类：讽刺式类比、陈词滥调与贬损套语 |
| 新增 | `lf_new_neg_limited_framing` | MicroRepair | 排除never fails/too，收窄有限否定并加正面守卫 |
