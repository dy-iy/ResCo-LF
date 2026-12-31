# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面残差：预订纠纷、噪音睡眠、餐饮失望、尾段净极性、明确不推荐；3条语篇净极性加2条模式。；PrecisionSurgeon: 收紧三个LF边界：正向词库补否定/失望词与强负守卫，房间负向改为词边界并加正面占优守卫，拒绝短语仅认酒店宾语且正面语境弃权。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 补否定/失望类负词，去重叠计数，强负时抬高阈值 |
| 新增 | `lf_neg_food_buffet` | MicroRepair | 移除弱否定/可反转词，要求强负面词邻近餐饮词并加否定前缀守卫。 |
| 新增 | `lf_neg_not_recommend_verdict` | CoverageSynthesizer | 显式不推荐/不再来/不值得等结论短语，覆盖负面判定。 |
| 新增 | `lf_neg_tail_net_balance` | CoverageSynthesizer | 长文本负面净极性，后35%加权，捕捉先扬后抑差评。 |
