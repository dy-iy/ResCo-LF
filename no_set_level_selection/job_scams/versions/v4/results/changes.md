# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 覆盖scam申请链接/模板/海外中介子簇与非scam岗位细节子簇，3条词典平衡+2条模式；PrecisionSurgeon: 收紧三个高误报LF，增加正规岗位信号与诈骗线索门槛。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_scam_apply_link_directive` | CoverageSynthesizer | scam：以链接申请/下拉菜单/MS Word简历/致电为特征的招募流程 |
| 新增 | `lf_scam_apply_process_lex_balance` | CoverageSynthesizer | scam：海外中介问候语+简历索要词净压倒正规JD词 |
| 新增 | `lf_scam_jobboard_template_fields` | CoverageSynthesizer | scam：职位板模板字段与前置编号标识的拼凑式招聘条目 |
| 新增 | `lf_non_scam_role_detail_balance` | CoverageSynthesizer | non-scam：销售/客服/设计岗位细节与协作词加权净分高 |
