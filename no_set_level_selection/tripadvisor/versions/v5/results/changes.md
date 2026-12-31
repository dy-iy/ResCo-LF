# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准negative残差：星级与预期落差、地段好但房间差、睡眠舒适度、餐饮与预订服务；以词典净极性+对比模式提升负类召回。；PrecisionSurgeon: 价值词加否定/边际语境过滤并移除过宽强触发；正负词典加否定守卫与词界；期望失败加词界与正负比守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_balance_net` | PrecisionSurgeon | 补充否定式负面判定与正向词被否定跳过，避免假正向 |
| 修改 | `lf_neg_expectation_failure_lex` | PrecisionSurgeon | 加词界与否定跳过，than/as expected不算违约，正向主导则弃权 |
| 新增 | `lf_neg_sleep_discomfort_lex` | MicroRepair | 增加否定词前置守卫、嘈杂缓解语境及正向词阈值，过滤正评误伤 |
| 新增 | `lf_neg_food_dining_lex` | CoverageSynthesizer | 负类：餐饮负面净极性，覆盖食物差、冷餐、选择少。 |
| 新增 | `lf_neg_star_mismatch` | CoverageSynthesizer | 负类：星级/价值不匹配短语，覆盖“不配四星、不值”残差。 |
