# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对负面残差簇：混合长评尾部净负、卫生质量、性价比和房间缺陷，采用加权词表与结论结构。；PrecisionSurgeon: 对三个问题LF收紧边界：加负面语境守卫、词边界计数与否定正向处理，delete_delta_q>0者并列删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommend_or_return` | PrecisionSurgeon | 加句级负面语境守卫，排除推荐他处 |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 词边界计数+否定正向扣减+强负面加权 |
| 新增 | `lf_neg_lexicon_tail` | CoverageSynthesizer | 长文本净负词表，尾部35%加权，覆盖混合差评。 |
| 新增 | `lf_neg_hygiene_quality` | CoverageSynthesizer | 卫生/房间质量强负面词与正向抵消，瞄准脏乱差。 |
| 新增 | `lf_neg_value_expectation` | CoverageSynthesizer | 性价比和星级落差短语，捕捉不值/不推荐。 |
