# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮补 sexist 泛化、辱骂和本质化子簇，以及 not sexist 的性别讨论、短对话；优先用带语境排除的正则；PrecisionSurgeon: 收紧URL与引用LF的非性别歧视判定，补复数辱词与贬损/排除泛化守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_citation_context` | PrecisionSurgeon | 补all-women/贬损词守卫，误伤到女性泛化时改弃权 |
| 新增 | `lf_sexist_profanity_female_insult` | CoverageSynthesizer | 辱骂女性词与强度词、暴力威胁或指向性结构组合时判1 |
| 新增 | `lf_sexist_essentialist_desire` | CoverageSynthesizer | 本质化女性欲望、物质化和能力贬低的刻板印象子簇 |
| 新增 | `lf_sexist_generic_female_generalization` | CoverageSynthesizer | 识别对女性群体的全称贬损断言和去人性化断言，并排除新闻语境 |
| 新增 | `lf_not_sexist_conversational_she` | CoverageSynthesizer | 短对话含 she/her 的约会建议或回应，且没有辱骂词时判0 |
