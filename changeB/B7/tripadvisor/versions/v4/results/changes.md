# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 负类残差：尾部加权净极性、强负面强度、转折尾段判定、设施缺陷、服务预订失误；PrecisionSurgeon: 收紧三个问题LF边界：加否定与语境守卫、扩充正负词权重并提高阈值。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_strong_intensity_lex` | CoverageSynthesizer | 强负面词至少两次且压过赞美词，锁定明确负类 |
| 新增 | `lf_neg_service_booking_mixup_lex` | CoverageSynthesizer | 服务与预订失误多线索判负，覆盖入住纠纷残差 |
| 新增 | `lf_neg_facility_shortfall_lex` | CoverageSynthesizer | 硬件房间缺陷多为负面，并要求缺陷超过赞美数量 |
| 新增 | `lf_neg_tail_net_lex` | CoverageSynthesizer | 尾部与转折后加权负净极性，覆盖长文本混合评价 |
