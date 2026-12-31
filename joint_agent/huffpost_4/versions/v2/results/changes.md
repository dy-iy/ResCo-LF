# v1 → v2

本轮决策：新增 LF。JointAgent: 新增世界2、商业2、科技1条；收紧3条问题LF误伤边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_business_enterprise_work` | JointAgent | 商业：企业/创业/雇佣多词共现，补商业残差并排除科技产品文 |
| 新增 | `lf_world_conflict_authority` | JointAgent | 世界：地缘冲突与官方/抗议线索共现，覆盖朝核与抗议类残差 |
| 新增 | `lf_scitech_science_research` | JointAgent | 科技：科学/太空/生物/脑科学线索，补科技残差 |
| 新增 | `lf_world_leader_geopolitics` | JointAgent | 世界：领导人+国际议题，排除纯财经与奥运政治误伤 |
| 新增 | `lf_business_finance_economy` | JointAgent | 商业：经济金融多词共现，排除科技与体育交易误判 |
