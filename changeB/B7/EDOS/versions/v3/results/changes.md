# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准正类泛化贬女、欲望刻板与结合语境的辱称；负类补充性别议题讨论与反男/建议场景。；PrecisionSurgeon: 收紧两个 not_sexist LF 的 URL/引用语境守卫，避免对含性别贬损内容误判为0；未删任何LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 删除降分；原LF遇URL+女性词即判0过宽；补充贬损/概括/规避/暴力守卫。 |
| 修改 | `lf_not_sexist_citation_context` | PrecisionSurgeon | 引用词触发过宽；补充辱骂、概括贬损、暴力及排斥女性政治表述守卫。 |
| 新增 | `lf_sx_miso_context_lex` | CoverageSynthesizer | 语境感知辱称与厌女短语，排除否定和谴责。 |
| 新增 | `lf_sx_general_women_negative` | CoverageSynthesizer | 覆盖将女性泛化为负面/物化对象的类1模式。 |
| 新增 | `lf_ns_men_or_casual_advice` | CoverageSynthesizer | 覆盖批评男性或普通恋爱建议且无厌女词的0文本。 |
