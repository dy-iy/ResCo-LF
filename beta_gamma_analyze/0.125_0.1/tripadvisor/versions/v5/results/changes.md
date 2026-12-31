# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对负面残差簇：预订纠纷、失望房况、度假村劝退、转折尾段负向，采用词典净值与精准模式。；PrecisionSurgeon: 收紧食物健康、正负词典与拒斥LF边界，补否定/反语/设施老化守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 补设施老化负面、尾部拒访否定和disappoint守卫，压误报 |
| 修改 | `lf_neg_food_health_lexicon` | PrecisionSurgeon | 拆分强/弱食安词，加正向主导守卫，避免通用差评误触 |
| 新增 | `lf_new_neg_booking_dispute` | MicroRepair | 收紧强触发邻接、缩小域词并加正面语境守卫 |
| 新增 | `lf_new_neg_waste_resort` | CoverageSynthesizer | 识别别浪费钱/烂度假村/糟糕体验等强负面短语，覆盖度假村劝退簇。 |
| 新增 | `lf_new_neg_narrative_net` | CoverageSynthesizer | 负面长文净值+尾段加权，覆盖失望/脏旧/服务差/纠纷等残留。 |
