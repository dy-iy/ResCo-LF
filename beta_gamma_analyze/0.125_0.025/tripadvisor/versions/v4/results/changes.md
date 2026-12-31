# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负面残差子簇：设施缺陷、服务态度、价值费用、承诺违背、睡眠噪音，采用尾段加权净极性与精准模式。；PrecisionSurgeon: 收紧期望落差触发、为好评员工加否定守卫、正向词典加负面否决与泛化负词

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 前置强负面或否定推荐守卫，避免差评顺带称赞员工 |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 加否定推荐否决与泛化负词，去重短语并加重尾部负面 |
| 新增 | `lf_neg_facility_lexicon_balance` | CoverageSynthesizer | 负面类设施/房间缺陷净极性，尾段加权，与现有房间缺陷规则互补。 |
| 新增 | `lf_neg_staff_attitude_balance` | CoverageSynthesizer | 负面类服务态度/投诉处理净极性，强调尾段冷漠、推诿、未解决。 |
| 新增 | `lf_neg_sleep_noise_balance` | MicroRepair | 增加否定与事后消解守卫，要求核心睡眠/噪音证据并做正向平衡。 |
