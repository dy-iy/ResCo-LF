# v3 → v4

本轮决策：新增 LF。JointAgent: 优先补强负面长文本尾段与预订收费边界，收紧三条问题LF误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_booking_charge_conflict` | JointAgent | 覆盖预订确认、收费及政策冲突的负面根因。 |
| 新增 | `lf_neg_strong_lexicon_balance` | JointAgent | 负面优先，强负面词加权尾段净分，覆盖混合长评。 |
| 新增 | `lf_neg_noise_parking_disturbance` | MicroRepair | 收紧噪音需强负面并排除最小化，停车仅明确问题 |
| 新增 | `lf_neg_star_expectation_gap` | JointAgent | 瞄准星级宣传与实际服务不匹配的负面样本。 |
