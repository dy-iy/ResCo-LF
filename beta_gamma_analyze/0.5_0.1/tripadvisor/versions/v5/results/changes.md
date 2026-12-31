# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面残差：失望/预订纠纷/房间价值；用净极性尾段加权与结构告警提升负面召回；PrecisionSurgeon: 收紧员工态度词边界并消歧 patronizing；盗窃需负向语境；正向词典补负词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 补充 bad/disappointed/dated/not returning 等通用负向词，保留原打分 |
| 修改 | `lf_neg_staff_attitude_lex` | PrecisionSurgeon | 加词边界与否定守卫，排除 patronizing+场所的动词义 |
| 修改 | `lf_neg_theft_pattern` | PrecisionSurgeon | 盗窃触发需负向语境，排除推荐/好评并存；beware 去掉泛化 charge |
| 新增 | `lf_neg_booking_dispute_struct` | CoverageSynthesizer | 预订/超售/确认纠纷结构，瞄准预订失败簇。 |
| 新增 | `lf_neg_room_value_ledger` | CoverageSynthesizer | 房间条件与性价比净分，覆盖房间小/旧/不值。 |
