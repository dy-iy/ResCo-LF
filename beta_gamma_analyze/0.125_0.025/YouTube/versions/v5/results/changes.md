# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 本轮瞄准spam残差（全角混淆链接、点赞年份诱导、重复短语刷屏），并补充ham歌曲线索与批评意见，共5条互补候选。；PrecisionSurgeon: 收紧怀旧歌曲线程：补充自我推广与互动诱饵的否定条件，years 需怀旧语境

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_critical_opinion_no_promo_ham` | CoverageSynthesizer | 歌曲/视频负面评价且无推广互动，覆盖非推广批评类ham。 |
| 新增 | `lf_repetitive_phrase_spam` | CoverageSynthesizer | 长文本中同一短语重复≥3次，捕捉祈祷/复制刷屏。 |
| 新增 | `lf_thumbs_watch_year_bait_spam` | CoverageSynthesizer | 识别thumbs up/观看年份等互动诱导，补足残留点赞刷屏。 |
