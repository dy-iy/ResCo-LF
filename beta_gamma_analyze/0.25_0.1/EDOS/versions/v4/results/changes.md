# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准0类中性讨论/建议/正面评价与1类以偏概全/厌女意识形态，采用结构化与模式互补；PrecisionSurgeon: 修3个LF：暴力LF加引用/新闻守卫并给删除候选；URL LF补审查辱骂；泛化LF加引用/非性物化守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补审查辱骂正则与问句边界，宽derog窗口减少误投0 |
| 修改 | `lf_sexist_dehumanize_violence` | PrecisionSurgeon | 排除动词object、引用/新闻与经文列举语境，保留直接贬损 |
| 新增 | `lf_sexist_women_overgeneralization` | CoverageSynthesizer | 全称/类化贬损女性与固化行为断言，覆盖1类泛化簇 |
| 新增 | `lf_not_sexist_advice_reassurance` | CoverageSynthesizer | 情感建议/鼓励语且无性别辱称，覆盖0类残差建议簇 |
| 新增 | `lf_sexist_ideology_objectification` | CoverageSynthesizer | 厌女圈术语、物化与应然服从表述，覆盖1类意识/角色簇 |
