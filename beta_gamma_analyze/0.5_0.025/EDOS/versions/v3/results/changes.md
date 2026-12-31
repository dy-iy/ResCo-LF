# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖1类泛化贬低、刻板印象、暴力敌意，及0类中性分析与约会建议；PrecisionSurgeon: 收紧URL/citation LF返回0条件并补全蔑称匹配；零触发gender_roles建议删除

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_sexist_gender_roles` | PrecisionSurgeon | 验证集零触发、覆盖近零且无删留收益，属死规则 |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补全复数蔑称与泛化侮辱窗口，收紧返回0条件 |
| 新增 | `lf_new_sexist_violent_hostility` | CoverageSynthesizer | 女性目标加暴力、处刑、非人化敌意表达 |
| 新增 | `lf_new_sexist_women_generalized_neg` | CoverageSynthesizer | 泛化贬低女性群体或断言女性本能缺陷 |
| 新增 | `lf_new_not_sexist_dating_advice` | CoverageSynthesizer | 无辱骂的约会追求/拒绝应对建议 |
