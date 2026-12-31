# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补 spam 引流/求赞/域名互动三类，ham 短感叹与周年怀旧两类。；PrecisionSurgeon: 收紧评价类LF的引流守卫，并给删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_video_opinion` | PrecisionSurgeon | delete_delta_q>0，评估覆盖价值有限 |
| 新增 | `lf_checkout_cta_spam` | CoverageSynthesizer | spam：check out+my/our 目标物或 please check out 引流 |
| 新增 | `lf_anniversary_reflection_ham` | CoverageSynthesizer | ham：N年 old/ago/soon 怀旧感慨，排除推广词 |
| 新增 | `lf_like_begging_spam` | CoverageSynthesizer | spam：顶评/求赞加情感诉求的长篇乞讨评论 |
| 新增 | `lf_short_pure_interjection_ham` | CoverageSynthesizer | ham：≤30字纯感叹/称赞短评且无推广线索 |
