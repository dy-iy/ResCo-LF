# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: class1:女性条件限制/能力贬低/RT负评；class0:MKR话题/反歧视元评论；PrecisionSurgeon: 收紧三个LF的语境守卫：排除媒体/个体指代及性别角色贬损模式，保留原覆盖。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_nonsexist_url_report` | PrecisionSurgeon | 补充性别排斥/免责声明/思维定式守卫，URL不再放行 |
| 修改 | `lf_nonsexist_womensday_tag` | PrecisionSurgeon | 增加反女权与性别角色刻板守卫，避免节日标签误判 |
| 新增 | `lf_nonsexist_mkr_topic` | CoverageSynthesizer | MKR话题为中性娱乐讨论，具高精度泛化信号 |
| 新增 | `lf_sexist_female_condition` | CoverageSynthesizer | 条件式女性应/不应做某事，扩展现有exclusion |
| 新增 | `lf_sexist_gender_inferiority` | CoverageSynthesizer | 性别群体+贬损形容词或能力否定，跨事件泛化 |
