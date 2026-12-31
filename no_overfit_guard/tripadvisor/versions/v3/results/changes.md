# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对负类预订/设施/噪声残差以lexicon_balance与pattern补覆盖, 并行两条长文本正类尾段净极性候选；PrecisionSurgeon: 收紧推荐/回避LF误伤守卫，并为正向词表补噪声类负词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommend_or_return` | PrecisionSurgeon | 删除收益为正，作为备选外科方案 |
| 新增 | `lf_neg_mixed_tail_lexbal` | CoverageSynthesizer | 负类: 针对 faded glamour/噪声残差, 负词尾段双倍权重 |
| 新增 | `lf_neg_broad_lexbal` | CoverageSynthesizer | 负类: 宽泛否定词+转折后35%加权, 压住混评中正面稀释 |
| 新增 | `lf_pos_experience_lexbal` | CoverageSynthesizer | 正类: 品质/舒适/便利词净极性+尾段加权, 覆盖残余长评 |
| 新增 | `lf_neg_facility_service_pattern` | CoverageSynthesizer | 负类: 设施失效/噪声/拒绝服务多线索共现或明确不再来 |
