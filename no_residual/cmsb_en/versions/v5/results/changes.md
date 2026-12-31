# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮以3条性别歧视（角色能力贬损、群体本质化、双标角色规训）和2条非歧视（反歧视话语、中性性别问答）互补覆盖落后类别。；PrecisionSurgeon: 收紧否定/免责与对话类误伤，删除低覆盖对话LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_nonsexist_conversation` | PrecisionSurgeon | 补入male及should/abolish等规范性主张线索即弃权 |
| 新增 | `lf_sexist_gendered_double_standard` | CoverageSynthesizer | 瞄准约会、兴趣、职业与活动中的性别双标和角色规训。 |
| 新增 | `lf_nonsexist_antisexism_counter` | MicroRepair | 收紧自称非性别歧视后接but的辩护语境，并避免right方向词误匹配 |
| 新增 | `lf_sexist_role_competence_dismiss` | CoverageSynthesizer | 瞄准以性别为由贬损女性职业/运动/技术参与能力的断言。 |
