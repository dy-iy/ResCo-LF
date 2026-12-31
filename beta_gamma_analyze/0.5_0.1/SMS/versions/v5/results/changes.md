# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖ham残差：口语反应、故事闲聊、个人问句；补spam付费电话与成人引流。；PrecisionSurgeon: lf_media_promo_spam 需区分咨询下载与推广，加入疑问/个人求助守卫并仅对推广类媒体词加CTA触发

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_media_promo_spam` | PrecisionSurgeon | 误判咨询下载为垃圾；拆分为推广媒体词+CTA与下载+服务框架，疑问/求助句型弃权 |
| 新增 | `lf_spam_premium_call_pattern` | CoverageSynthesizer | 长号码或按分钟计费+呼叫动作，抓付费短信。 |
| 新增 | `lf_casual_reaction_ham` | CoverageSynthesizer | 口语反应词净分，覆盖yeah/ok/got类短聊。 |
| 新增 | `lf_spam_adult_invite_combo` | CoverageSynthesizer | 成人/约会词结合长号码或强CTA，抓引流。 |
| 新增 | `lf_personal_query_ham` | CoverageSynthesizer | 个人问句/计划，含I/u/you与time/ok，排除推广。 |
