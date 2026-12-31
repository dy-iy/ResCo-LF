# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 覆盖ham短评赞美/外语致歉与spam比价清单、追踪链接、联系引流残差

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_apology_emoticon_reaction` | CoverageSynthesizer | 覆盖ham非母语致歉短评与带表情的简短正面反应 |
| 新增 | `lf_spam_tracking_url_bare_link` | CoverageSynthesizer | spam带追踪/联盟参数的链接，或除链接外几乎无内容 |
| 新增 | `lf_ham_positive_praise_balance` | CoverageSynthesizer | 覆盖ham对歌曲/表演的纯欣赏长评，排除推广线索，后段加权 |
