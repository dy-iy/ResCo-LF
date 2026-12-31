# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖ham短评论/怀旧song-years与spam无链check out、求赞长文、社媒CTA链接。；PrecisionSurgeon: lf_video_opinion 收紧订阅/评论诱导守卫，避免把“sub me”或“like this comment”当作真实评价

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 补充词形变体与评论诱导模式守卫，排除“sub me”“like this comment”类引流评价 |
| 新增 | `lf_short_nonpromo_ham` | CoverageSynthesizer | 极短且无推广/链接线索的感叹重复评论判正常。 |
| 新增 | `lf_checkout_cta_shout_spam` | CoverageSynthesizer | 补无链接的check out自我推广与全大写短喊话。 |
| 新增 | `lf_comment_begging_spam` | CoverageSynthesizer | 瞄准求赞、求订阅、自称没钱推广的长篇乞求评论。 |
| 新增 | `lf_nostalgia_song_balance_ham` | CoverageSynthesizer | 用年限/怀旧+歌曲音乐线索识别正常怀旧评论。 |
