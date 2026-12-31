# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准spam裸链接、求关注、求点赞子簇与ham歌龄怀旧、短词重复喊唱子簇；PrecisionSurgeon: 视频评价LF误收求赞与求订阅句，补充通用守卫收紧边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_chant_or_name_ham` | CoverageSynthesizer | 超短且含重复词或仅由极短词组成的喊唱/点名式评论，无推广线索 |
| 新增 | `lf_song_age_nostalgia` | CoverageSynthesizer | 带年数时间跨度并提及歌曲或时光流逝的怀旧评论，排除推广 |
| 新增 | `lf_follow_subscribe_plea` | CoverageSynthesizer | 含subscribe/follow且带请求语气或自述频道，排除我已订阅 |
| 新增 | `lf_comment_vote_begging` | CoverageSynthesizer | 请求给本评论点赞、顶帖或支持以改变人生的乞求式表达 |
| 新增 | `lf_link_only_promo` | CoverageSynthesizer | 仅含链接或网址、几乎无正文陈述的评论，不含正面评价词 |
