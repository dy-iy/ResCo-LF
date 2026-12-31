# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: negative召回落后：尾段极性净分、转折贬义尾判、性价比不值、否定正面、房间硬件五路互补；PrecisionSurgeon: 删除两个低增益正类LF，保留正词典并加否定守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 剔除被否定正词，要求负词不占优且分数更高 |
| 新增 | `lf_neg_negated_positive` | CoverageSynthesizer | 否定词后数词内接正面词(not good/not worth)，捕捉否定式差评，需配负证据 |
| 新增 | `lf_neg_room_condition2` | CoverageSynthesizer | 房小、脏、臭、隔音差、无热水、设施坏等硬件投诉，覆盖房间类残差 |
| 新增 | `lf_neg_value_money` | CoverageSynthesizer | 不值、被宰、额外收费等短语加负面证据，覆盖价格性价比投诉型negative |
| 新增 | `lf_neg_lexicon_tail` | CoverageSynthesizer | 尾段加权负极性净分，先减正词，减少混合评价误判，提升长文negative覆盖 |
