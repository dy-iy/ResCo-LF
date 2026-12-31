# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补 class1 概括贬损/暴力去人化与 class0 分析讨论/建议回复；PrecisionSurgeon: 收紧URL与引用类LF的歧视排除边界，并删除休眠角色LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 扩展复数侮辱词及概括/排斥/贬低模式，修复漏判正例 |
| 修改 | `lf_not_sexist_citation_context` | PrecisionSurgeon | 补复数侮辱词、形容词前置及暴力/从属模式，减少将歧视判0 |
| 新增 | `lf_sexist_generalized_negative_predicate` | CoverageSynthesizer | 女性主语+概括性贬损谓语，规避否定与尊重语境 |
| 新增 | `lf_not_sexist_advice_reply` | CoverageSynthesizer | 中性情感建议/直接回应，无辱称与贬损即判0 |
| 新增 | `lf_sexist_stereotype_generalization` | CoverageSynthesizer | 全称/量化概括女性刻板印象与“女人只想要”类断言 |
