# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 补0类召回：房况、餐饮、预订、拒绝推荐及转折后净负极性，多用语篇净分。；PrecisionSurgeon: 收紧价值抱怨、否定推荐与服务失败触发，均为边界修复，不删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_late_contrast_lexicon` | CoverageSynthesizer | 用转折与总结段净负极性覆盖0类长文隐晦差评。 |
| 新增 | `lf_neg_booking_failure_pattern` | CoverageSynthesizer | 覆盖0类预订失败、重复收费、押金不退等结构性抱怨。 |
| 新增 | `lf_neg_food_resort_balance` | MicroRepair | 区分强弱负面词，要求强负面占优或正面极少，避免轻微抱怨误伤 |
