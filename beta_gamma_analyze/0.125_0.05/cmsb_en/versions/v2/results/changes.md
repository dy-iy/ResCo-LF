# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补齐非性别歧视(链接报道/女性话题标签/赞赏语境)与性别歧视(排斥性负面意见/群体贬损)残差子簇；PrecisionSurgeon: 收紧否认-转折型性别歧视LF：仅保留群体层面评论，排除指向特定个体及性别转换陈述

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_new_nonsexist_link_women_topic` | CoverageSynthesizer | 带链接且谈女性议题、无贬损词的报道/中性分享 |
| 新增 | `lf_new_nonsexist_appreciation_lex` | CoverageSynthesizer | 对女性的正面赞赏/爱意词组净分，无贬损线索才投票 |
| 新增 | `lf_new_sexist_negative_opinion_women` | CoverageSynthesizer | 针对女性/女性从业者的排斥性负面意见与不适合论 |
| 新增 | `lf_new_sexist_group_generalization` | CoverageSynthesizer | 把负面特质/能力不足泛化到整个女性群体的断言 |
| 新增 | `lf_new_nonsexist_womens_hashtag` | CoverageSynthesizer | 女性主题标签+正向庆祝/致敬语境且无贬损措辞 |
