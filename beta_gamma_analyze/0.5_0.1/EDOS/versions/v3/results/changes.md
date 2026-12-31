# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对正类1的厌女泛化、物化非人化、暴力威胁，以及负类0的平衡词表与疑问讨论，提出5条互补候选。；PrecisionSurgeon: 收紧两个not-sexist LF的过宽0判定，删除零覆盖角色LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_citation_context` | PrecisionSurgeon | 加全称贬损、暴力、排斥及伪引用排除，收窄0判定。 |
| 新增 | `lf_sexist_misogyny_lexicon_balance` | CoverageSynthesizer | 瞄准class1厌女泛化与侮辱词组合，按词表强度加权并处理否定。 |
| 新增 | `lf_sexist_violent_wish` | CoverageSynthesizer | 针对class1暴力威胁和应得伤害表达，结合女性指称并过滤否定。 |
| 新增 | `lf_not_sexist_lexicon_balance` | CoverageSynthesizer | 针对class0平衡词表，依赖高精度泛化线索并排除敌对与贬损泛化。 |
