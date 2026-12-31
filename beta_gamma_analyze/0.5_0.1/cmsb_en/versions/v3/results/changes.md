# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖sexist三类残差(规范性角色/能力贬低/群体贬损)与non-sexist良性提及、无性别词，3:2分配；PrecisionSurgeon: 两个LF均保留并收紧边界：否定歧义LF仅保留群体泛化，链接非歧视LF排除角色限制语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_nonsexist_link_women_topic` | PrecisionSurgeon | 排除性别角色限制语境（含弯引号与角色禁令句式），改为弃权 |
| 新增 | `lf_new_nonsexist_no_gender_terms` | CoverageSynthesizer | non-sexist：全文无性别指向词且无脏话的日常交流/节目吐槽 |
| 新增 | `lf_new_sexist_prescriptive_role` | CoverageSynthesizer | sexist：应然/期望/家庭角色归位等规范性表述，反歧视词弃权 |
| 新增 | `lf_new_sexist_competence_dismissal` | CoverageSynthesizer | sexist：体育/驾驶/认知能力贬低女性群体，排除反歧视与统计讨论 |
| 新增 | `lf_new_sexist_group_devalue_lex` | CoverageSynthesizer | sexist：性别群体词+负面评价词+主观标记，遇反歧视/肯定词弃权 |
