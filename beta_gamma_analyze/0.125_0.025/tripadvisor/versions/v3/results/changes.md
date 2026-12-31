# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类召回：全局净极性、房间服务缺陷、尾部转折与期望落差模式；PrecisionSurgeon: 收紧正类LF边界与否定守卫；低覆盖高误伤项附删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 改词边界计数，排除unfriendly/环保friendly并增补否定惩罚 |
| 新增 | `lf_neg_service_value_balance` | CoverageSynthesizer | 瞄准服务与价格抱怨，强负词+尾部加权 |
| 新增 | `lf_neg_late_turn_balance` | CoverageSynthesizer | 瞄准后段负向转折综述，晚期悲观判定 |
| 新增 | `lf_neg_expectation_gap_pattern` | CoverageSynthesizer | 瞄准星级/预期落差与误导表述的精准模式 |
| 新增 | `lf_neg_room_defect_balance` | CoverageSynthesizer | 瞄准房间设施缺陷子簇，多缺陷净分抑制误报 |
