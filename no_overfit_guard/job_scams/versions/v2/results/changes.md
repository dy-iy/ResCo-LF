# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖 scam 的企业样板文、空洞文员、斜杠标题及 non-scam 的团队文化和运营合规子簇，用词典平衡与结构正则扩展低召回。；PrecisionSurgeon: 删除或收紧两个正收益问题LF，补充诱骗/佣金负面守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_team_responsibilities` | PrecisionSurgeon | 删除收益正且误将诈骗文本判正常，覆盖可替代 |
| 新增 | `lf_new_role_development_nonscam` | CoverageSynthesizer | 岗位职责/团队产品设计等正规招聘语篇线索占优且无诈骗话术→判正常 |
| 新增 | `lf_new_corp_boilerplate_scam` | CoverageSynthesizer | 企业样板话术密度高且缺少具体任职要求→判诈骗 |
| 新增 | `lf_new_clerical_vague_scam` | CoverageSynthesizer | 空洞文员职责堆叠且无任职要求/斜杠急聘→判诈骗 |
| 新增 | `lf_new_slash_title_scam` | CoverageSynthesizer | 多斜杠拼接职位名、急聘感叹号或拼写错乱的文员标题→判诈骗 |
