# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 本轮瞄准spam残差：订阅+链接合流、互动诱饵、短链/分隔域名重定向；补一条评论观点型ham；PrecisionSurgeon: 收紧 lf_years_nostalgia_ham：新增三类通用守卫，分别覆盖自推广、求关注和求支持语境；命中后先弃权，避免把引流内容判为 ham。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spaced_domain_redirect` | CoverageSynthesizer | 用空格拆散域名并伴随访问/获利词的引流 |
| 新增 | `lf_opinion_critique_no_promo_ham` | CoverageSynthesizer | 谈歌曲/表演的评价与怀旧情绪且无任何推广词即ham |
| 新增 | `lf_subscribe_cta_with_link` | CoverageSynthesizer | 订阅/求粉与链接或自家频道同时出现即判spam |
| 新增 | `lf_engagement_bait_imperative` | CoverageSynthesizer | 点赞本评论/评论区号召等互动诱饵，常与订阅同现即spam |
| 新增 | `lf_obfuscated_shortlink_redirect` | CoverageSynthesizer | 短链域名或要求删除空格/复制粘贴的混淆跳转链接 |
