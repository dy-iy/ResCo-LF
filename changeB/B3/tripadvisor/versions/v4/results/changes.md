# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 负类召回落后：用尾部加权负向词典、失望/不推荐短语、转折后净负、房间设施与员工失职模式补齐残差；PrecisionSurgeon: 收紧推荐/拒绝误触发，增补通用负面语境守卫，保留高价值LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_service_misconduct` | CoverageSynthesizer | 员工无礼不帮忙、预订失误等失职模式，覆盖服务负评 |
| 新增 | `lf_neg_room_facility_lexicon` | CoverageSynthesizer | 房间脏破、异味、设施损坏词汇组合，覆盖客房条件负评 |
| 新增 | `lf_neg_contrast_leadin_tail` | CoverageSynthesizer | 正向开头+转折后净负，捕捉好坏参半长评（残差簇2） |
