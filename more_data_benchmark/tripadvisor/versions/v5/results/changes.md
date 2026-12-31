# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: negative残差：期望落差、性价比、服务食物失败、转折后净负面；2条净极性+pattern+structural+1正向尾部；PrecisionSurgeon: 三个问题LF均delete_delta_q<0，保留并收紧：加否定/转折/近邻/修复语境守卫，去宽泛兜底。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_booking_dispute` | PrecisionSurgeon | 强模式排除否定前缀，弱配对改为60字内邻近共现 |
| 新增 | `lf_pos_tail_verdict_mixed` | CoverageSynthesizer | 正向尾部/总结段判定，覆盖正样本弃权而不过拟合 |
| 新增 | `lf_neg_expectation_gap` | CoverageSynthesizer | 期望落差/不回头等显式负面表述，补negative召回 |
| 新增 | `lf_neg_service_food_failure` | CoverageSynthesizer | 服务食物运营失败子簇：短语净分+转折段加权 |
