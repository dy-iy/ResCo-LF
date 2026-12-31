# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦class1泛化贬低/物化/约会刻板三类残差与class0新闻、关系建议语境，新增正则互补覆盖。；PrecisionSurgeon: 三处LF均按语义边界收紧：补词边界、限同句、删过宽近邻匹配、增加语境/否定守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sexist_dehumanizing_description` | PrecisionSurgeon | 加词边界并限同句且排除否定归属，避免跨句与子串误伤 |
| 修改 | `lf_new_class0_generic_profanity` | PrecisionSurgeon | 扩展女性词并新增性别议题/泛化/性化守卫，减少漏判为0 |
| 新增 | `lf_new_class0_relationship_advice_conversation` | CoverageSynthesizer | class0: 关系/情感建议对话(第一二人称+性别指代)且无辱词 |
| 新增 | `lf_new_class1_women_negative_essence` | CoverageSynthesizer | class1: 'women are负形容词'及always刻板，含否定与问句护栏 |
