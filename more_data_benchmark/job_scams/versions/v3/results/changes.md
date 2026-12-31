# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻class0大残差：专业招聘语篇净极性、章节结构与任职要求范式，兼顾class1诈骗话术；PrecisionSurgeon: 收紧三个LF：剔除通用词触发，补充职业/资质守卫，要求更强诈骗信号

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_scam_pitch_balance` | PrecisionSurgeon | part time/flexible hours/unlimited等通用词误伤，改具体短语并提高阈值 |
| 新增 | `lf_scam_vacancy_apply_pattern` | CoverageSynthesizer | class1：群发职位+截止催促+转发简历快速处理等典型骗局话式 |
| 新增 | `lf_prof_role_lexicon` | CoverageSynthesizer | class0：Responsibilities/Benefits/team等正向词净分高且无高薪诱骗词 |
| 新增 | `lf_professional_requirement_balance` | CoverageSynthesizer | class0：年限/学历/技能要求密集且几乎无诱骗词 |
| 新增 | `lf_posting_sections_structural` | MicroRepair | 收紧结构阈值并补充通用诈骗套话与模板格式守卫 |
