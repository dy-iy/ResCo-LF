# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负面残差簇：性价比期待落差、餐饮差评、噪音不适、混合失望话语、严格负面判决；以词典平衡和模式互补。；PrecisionSurgeon: 收紧两条负向LF边界并加正向否定习语/语境守卫；高精度staff LF另附删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_helpful_staff` | PrecisionSurgeon | delete_delta_q>0，删除可小幅涨分，其余正向LF可补位 |
| 新增 | `lf_neg_food_dining_lex` | CoverageSynthesizer | 负面簇0：度假村餐饮差评，食物差词净分与正面词抵消。 |
| 新增 | `lf_neg_noise_comfort_lex` | CoverageSynthesizer | 负面簇1/2：噪音与睡眠不适，与清洁/服务类既有LF互补。 |
| 新增 | `lf_neg_mixed_disappointment_markers` | CoverageSynthesizer | 负面簇1：先扬后抑的失望话语与期望落差短语。 |
| 新增 | `lf_neg_strict_verdict_global` | CoverageSynthesizer | 负面簇1/2：严厉负面判决，排除“不住别处”等正面完成语。 |
