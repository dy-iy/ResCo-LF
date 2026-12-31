# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负类失望转折/制作缺陷与正类观看价值/工艺赞誉，三负两正词库与模式互补。；PrecisionSurgeon: 删弱推荐LF，收紧正判定语境与尾部分词否定，新增强负覆盖。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | PrecisionSurgeon | 删去可立即涨分且误伤明显 |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 扩展缩写否定并加强尾段负向覆盖 |
| 新增 | `lf_neg_disappoint_tail_balance` | CoverageSynthesizer | 负类：尾段失望/低质词净分压制早期褒扬。 |
| 新增 | `lf_pos_craft_praise_balance` | CoverageSynthesizer | 正类：表演与工艺赞誉词净分覆盖正残差。 |
| 新增 | `lf_neg_frustration_pattern` | CoverageSynthesizer | 负类：明确第一人称厌恶/弃看短语模式。 |
