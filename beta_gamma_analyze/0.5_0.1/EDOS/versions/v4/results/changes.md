# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 3条瞄准0类：性别议题中性讨论/政治公共讨论/澄清问句；2条瞄准1类：群体泛化贬损/物化非人化。；PrecisionSurgeon: 收紧暴力愿望的祈使与转述守卫，修复URL中性LF的复数辱词和泛化漏判，并处理无信号角色LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_sexist_gender_roles` | PrecisionSurgeon | 有效集零投票、覆盖近乎为零，删除无损失 |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补全辱词复数形式，新增代词指代泛化、排斥女性与贬低女性的模式，避免误判为不性别歧视 |
| 新增 | `lf_sexist_class_generalization` | CoverageSynthesizer | 1类：全称量化女性+负面/欲望泛化断言，排除研究语境 |
| 新增 | `lf_not_sexist_question_clarify` | CoverageSynthesizer | 0类：含女性词的澄清/求知型问句，无辱称 |
