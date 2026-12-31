# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 残差子簇覆盖：3条负面+2条正面；净极性尾部加权与显式推荐模式互补；PrecisionSurgeon: 三LF删除均掉分故保留；补尾段否定让步守卫、比较级排除与结论推荐反制

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_confusion_cheated_balance` | PrecisionSurgeon | 排除修饰真实事件/历史的负词；尾部正面推荐则弃权 |
| 修改 | `lf_pos_underrated_defense` | PrecisionSurgeon | 比较级后接this/that非辩护；尾部弃看词直接弃权 |
| 新增 | `lf_pos_tail_lexicon_balance` | CoverageSynthesizer | 正类：净正词+尾部加权，覆盖长评常规好评 |
| 新增 | `lf_neg_tail_lexicon_balance` | CoverageSynthesizer | 负类：净负词+尾部加权，覆盖长评常规差评 |
| 新增 | `lf_neg_dull_pacing_balance` | CoverageSynthesizer | 负类：节奏/剧情乏味词净差，瞄准拖沓差评 |
