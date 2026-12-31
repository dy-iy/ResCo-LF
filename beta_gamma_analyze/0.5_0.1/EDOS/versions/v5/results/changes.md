# v3 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准性别讨论类0与女性概括类1残差，3条0类2条1类，模式/词典/结构互补；PrecisionSurgeon: 收紧暴力祝愿与时事语境误报，修复URL否定LF复数漏判，扩充性别角色刻板覆盖

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 修复污名复数漏判，补充贬损形容词前置与否定女性能力/嘲讽女性框架，保留无侮辱才投0 |
| 新增 | `lf_sexist_women_negative_predicate` | CoverageSynthesizer | 捕捉women are+负面/物化判断及贬低女性存在→1 |
| 新增 | `lf_sexist_blanket_generalization` | CoverageSynthesizer | 捕捉all/every women刻板概括与everything women do→1 |
| 新增 | `lf_not_sexist_casual_chat_banter` | MicroRepair | 新增反女性贬损、概括及负面评价通用正则，命中即弃权，收紧0类边界 |
