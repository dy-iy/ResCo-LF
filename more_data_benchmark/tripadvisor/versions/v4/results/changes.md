# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补neg尾部净极性、预订纠纷、性价比与设施故障；正类补位置舒适；PrecisionSurgeon: 收紧三个LF的触发边界与负向证据门槛；三者删除收益均为负，故只做修改

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 统计负向词时排除被否定的词，并新增陈旧、隔音差等泛化模式；当强负向词出现在开头则弃权 |
| 新增 | `lf_neg_amenity_hygiene_failure` | CoverageSynthesizer | 无热水/空调故障/卫生问题强负向模式 |
| 新增 | `lf_pos_location_comfort_lex` | CoverageSynthesizer | 位置清洁舒适正向净分，补正类残差 |
| 新增 | `lf_neg_booking_dispute` | CoverageSynthesizer | 预订收费争议与负面结果词，补预订纠纷簇 |
| 新增 | `lf_neg_value_room_quality` | CoverageSynthesizer | 性价比与房间质量负向净分，补小旧房间簇 |
