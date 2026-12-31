# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补 class0 短评/闲聊/反问，spam 混淆域名与引流漏斗；PrecisionSurgeon: 删除零精度频道推广LF；评测反馈LF新增广告语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_comment_reaction_nonspam` | CoverageSynthesizer | 极短无链接无数字的即兴反应属正常评论 |
| 新增 | `lf_obfuscated_domain_link` | CoverageSynthesizer | (dot)/dot com 混淆域名与异常TLD领奖链接 |
| 新增 | `lf_informal_banter_nonspam` | CoverageSynthesizer | 闲聊语气词+感叹/表情积累判非广告评论 |
| 新增 | `lf_third_party_referral_funnel` | CoverageSynthesizer | 第三方站外检索+获利/得奖见证的引流结构 |
| 新增 | `lf_rhetorical_question_nonspam` | CoverageSynthesizer | 对作者或观点的反问质疑，且不含推广词 |
