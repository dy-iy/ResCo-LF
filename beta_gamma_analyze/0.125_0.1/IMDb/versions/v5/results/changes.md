# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负类混淆/无聊与混合评价残差3条；正类经典/表演赞誉残差2条。；PrecisionSurgeon: 修复正尾判、正判决短语与负方面批评：加否定/转折守卫、词边界与局部句法约束。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_tail_resolution` | PrecisionSurgeon | 词边界计数并加否定/转折守卫，补负面词，避免误把否定或弱褒当正向。 |
| 新增 | `lf_neg_confusion_pointless_lex` | CoverageSynthesizer | 负类残差：剧情无意义/无聊/拙劣词净负分，尾部加权 |
| 新增 | `lf_pos_classic_appreciation_lex` | CoverageSynthesizer | 正类残差：经典/杰作/推荐类净正评，尾部加权 |
| 新增 | `lf_neg_mixed_contrast_verdict_lex` | CoverageSynthesizer | 负类残差：转折后负面结论压倒正面词 |
| 新增 | `lf_pos_engagement_acclaim_lex` | CoverageSynthesizer | 正类残差：表演/情感/投入度赞誉净正分 |
