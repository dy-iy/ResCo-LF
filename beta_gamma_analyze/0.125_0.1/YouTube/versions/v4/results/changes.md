# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 重点补 spam 残差：价格清单、社媒关注导流、watch 链接促互；另用词典补音乐欣赏 ham。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_promo_imperative_lexicon` | CoverageSynthesizer | 推广祈使词典与欣赏词典净分对比，覆盖中长混合评论。 |
| 新增 | `lf_song_appreciation_ham` | CoverageSynthesizer | 音乐欣赏/情感词典命中≥2且含人称、无推广线索时判 ham。 |
| 新增 | `lf_video_link_engagement_spam` | CoverageSynthesizer | 视频链接搭配 like/subscribe 促互指令，或裸链接短评。 |
