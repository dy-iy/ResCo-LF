# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增诈骗类企业样板/多职位/泛化行政规则及正常类通用/营销设计规则，并精修或删除两条问题LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_team_responsibilities` | JointAgent | 增加企业样板/居家诈骗守卫并收窄职责表述。 |
| 新增 | `lf_nonscam_generic_job_cues` | JointAgent | 正常类通用岗位线索净分，规避样板与居家广告。 |
| 新增 | `lf_scam_corporate_boilerplate` | JointAgent | 瞄准诈骗类企业简介样板短语，至少命中2个罕见组合词。 |
| 新增 | `lf_scam_multi_title_generic` | JointAgent | 诈骗类多职位斜杠拼接+通用职责，覆盖行政/数据录入。 |
| 新增 | `lf_scam_generic_admin_duties` | JointAgent | 诈骗类无经验无福利的泛化行政职责堆砌。 |
