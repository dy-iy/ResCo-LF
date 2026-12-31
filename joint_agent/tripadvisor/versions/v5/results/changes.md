# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 针对负面召回补强：新增对比净极性、预订失败、房间退化、期望落差与位置舒适正向规则；收紧三条问题LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_tail_balance` | JointAgent | 加入强负词与尾部净负守卫，抑制负面长文中的正向误判。 |
| 新增 | `lf_neg_contrast_lexicon_balance` | JointAgent | 负面优先：长文对比净极性，尾部负面加权。 |
| 新增 | `lf_neg_room_deterioration_noise` | JointAgent | 负面优先：房间老化、设施故障与噪音/异味退化。 |
| 新增 | `lf_neg_reservation_failure_evidence` | JointAgent | 负面优先：预订/确认失败与收费冲突的显式证据。 |
| 新增 | `lf_pos_location_comfort_tail_v2` | JointAgent | 正向补强：位置/清洁/舒适尾段净正，负向少。 |
