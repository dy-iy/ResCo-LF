# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补负类低召回：净极性、劝退与先褒后贬；正类加赞语比例与表演好评；PrecisionSurgeon: 收紧推荐/判决短语守卫，净尾词加否定窗口与负面否决

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_praise_ratio` | CoverageSynthesizer | 正类褒贬比例净分，排除单个贬词误判 |
| 新增 | `lf_neg_backhanded_praise` | CoverageSynthesizer | 先褒后贬与不足dismiss模式，锁定混合负评 |
| 新增 | `lf_neg_lexicon_balance_v2` | CoverageSynthesizer | 负类净极性语篇评分，尾段加权，补低召回 |
| 新增 | `lf_neg_dismissal_phrases` | CoverageSynthesizer | 负类明确否定/劝退短语，覆盖未及评论 |
| 新增 | `lf_pos_performance_praise` | CoverageSynthesizer | 正类表演/剧情具体好评模式，提升正类覆盖 |
