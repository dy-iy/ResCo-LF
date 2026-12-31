# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准 non-spam 残差：歌曲询问、对比选择、假设反应、设备情感平衡、短梗反应；PrecisionSurgeon: 收紧频道推广触发条件，要求明确请求或订阅语并排除转述/防御语境；该LF覆盖极低、删后即涨分，并给删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_meme_reaction` | CoverageSynthesizer | 覆盖短梗/身份句式等非推广短反应评论 |
| 新增 | `lf_device_sentiment_balance` | CoverageSynthesizer | 语篇净情感覆盖设备/汽车长短评，转折后加权 |
| 新增 | `lf_comparison_choice_stance` | CoverageSynthesizer | 覆盖车型/设备间对比与选择立场的正常评论 |
| 新增 | `lf_hypothetical_reaction` | CoverageSynthesizer | 覆盖假设、条件与委婉批评类正常反应评论 |
| 新增 | `lf_song_timestamp_query` | CoverageSynthesizer | 覆盖歌曲/配乐名与时间点询问类正常评论 |
