# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 残差：正类泛化贬损/关系语境辱称/男女比较本质化；负类新闻讨论与中性疑问；PrecisionSurgeon: 三LF补女性贬称/性暴力/因果守卫，修 bitches? 正则并收紧对话 fallback。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_not_sexist_question_gender_neutral` | CoverageSynthesizer | 较长中性疑问句、无辱称无泛化判0 |
| 新增 | `lf_sexist_slur_relationship_context` | CoverageSynthesizer | 辱称+婚恋/性关系语境，排除引号引用判1 |
| 新增 | `lf_not_sexist_civil_discussion_markers` | CoverageSynthesizer | 含新闻/政治/研究中性标记且无辱称判0 |
| 新增 | `lf_sexist_women_generic_negative` | CoverageSynthesizer | 女性群体泛化+负面谓词/本质化断言判1 |
| 新增 | `lf_sexist_gender_comparative_putdown` | CoverageSynthesizer | 男女比较贬低、男性至上网络黑话判1 |
