# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补1类：去人格化、绝对化刻板、性贬损；补0类：关系讨论与平等支持；PrecisionSurgeon: 收紧三个not_sexist LF误触发守卫，补全贬损与概括模式。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补全遮蔽脏词、贬损泛化与物化女性守卫，避免URL+女性即判0。 |
| 修改 | `lf_new_not_sexist_social_media` | PrecisionSurgeon | 扩展脏词及标签词干，补年龄贬损与顺从刻板印象守卫。 |
| 新增 | `lf_new_sexist_sexual_derision` | CoverageSynthesizer | 女性语境加身体污名、交易化贬损词净分≥2判1 |
| 新增 | `lf_new_sexist_dehumanizing_lexicon` | CoverageSynthesizer | 女性语境下去人格化、物化词累计得分≥2判1，跳过否定 |
| 新增 | `lf_new_not_sexist_relationship_discussion` | MicroRepair | 扩展泛化/黑话/物化语境守卫，保留原双线索以保召回 |
| 新增 | `lf_new_sexist_generic_claims` | CoverageSynthesizer | 量化词+女性+负面谓词泛化刻板判1，排除否定与有权等 |
| 新增 | `lf_new_not_sexist_egalitarian_lexicon` | CoverageSynthesizer | 女性、性别语境中尊重同意平等词净分≥2判0 |
