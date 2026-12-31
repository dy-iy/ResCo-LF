# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 互补合成：3条类0（中性话语、无性别对象粗口、女性自述），2条类1（全称负面归因、商品化贬低）。；PrecisionSurgeon: 收紧URL非歧视LF误伤，加引述/元语言守卫，拓宽性别角色LF或删除

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_sexist_gender_roles` | PrecisionSurgeon | 验证集零投票、训练覆盖近零，属死规则可直接删除 |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 扩充贬损词与女性负面泛化守卫，减少带URL正例漏判 |
| 新增 | `lf_ns_profanity_no_gender_target` | CoverageSynthesizer | 类0：含粗口但无性别对象与辱称 |
| 新增 | `lf_sx_women_commodity_cynicism` | CoverageSynthesizer | 类1：女性商品化/动机贬低习语 |
| 新增 | `lf_sx_all_women_negative_pred` | CoverageSynthesizer | 类1：全称women+负面归因/动机句 |
| 新增 | `lf_ns_first_person_female` | CoverageSynthesizer | 类0：第一人称女性自述且无贬低 |
