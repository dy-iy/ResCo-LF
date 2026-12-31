# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖spam点赞乞求、好奇链接、社群拉人，及ham短评/怀旧时间簇，模式与结构规则互补。；PrecisionSurgeon: 给视频观点LF补互动诱导守卫，避免把求赞求订阅当正常评价。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 补sub me/点赞本评论/条件求订阅等诱导守卫，收紧误判。 |
| 新增 | `lf_short_clean_exclamation_ham` | CoverageSynthesizer | 瞄准ham短评、重复歌词回声、单名与短评价，排除推广词。 |
| 新增 | `lf_social_join_promo` | CoverageSynthesizer | 瞄准spam社群拉人、交友推广与全大写检查/订阅命令。 |
| 新增 | `lf_nostalgia_time_song` | CoverageSynthesizer | 瞄准ham中歌曲年龄、岁月怀旧与回忆时间线评论。 |
| 新增 | `lf_like_begging_spam` | CoverageSynthesizer | 瞄准spam中求赞、求顶、无广告预算式情感乞求。 |
