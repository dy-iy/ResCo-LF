# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增3条诈骗、2条正常规则；精修2条问题LF并提议删除2条低精度规则

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_nonscam_generic_job_cues` | JointAgent | 增加重定向/多职位守卫，保留高精度主干 |
| 新增 | `lf_scam_redirect_or_truncated_pitch` | JointAgent | 重定向链接/看更多/信息访问+职位词 |
| 新增 | `lf_scam_multi_title_hiring_sprint` | JointAgent | 开头多职位招聘+急需口吻，缺要求细节 |
| 新增 | `lf_nonscam_degree_or_certification_requirements` | JointAgent | 学位/年限/证书双要求，排除高薪话术 |
