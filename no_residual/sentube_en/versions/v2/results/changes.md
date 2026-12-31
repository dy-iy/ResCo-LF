# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮补充高泛化垃圾推广模式与短评/情感/影音质量非垃圾规则，优先提升两类召回。；PrecisionSurgeon: 收紧问题与评价LF的推广守卫，删除通道引流LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_feature_question` | PrecisionSurgeon | 移除price等广告高频词，加推广/URL守卫 |
| 新增 | `lf_casual_short_no_promo` | CoverageSynthesizer | 非垃圾：短评对话/疑问感叹且无推广链接词 |
| 新增 | `lf_promo_cta_link` | CoverageSynthesizer | 垃圾：短链/混淆域名/搜索引擎与站点引流 |
| 新增 | `lf_promo_rewards_signup` | CoverageSynthesizer | 垃圾：促销码/注册/免费奖励/应用下载引导 |
| 新增 | `lf_opinion_net_polarity` | CoverageSynthesizer | 非垃圾：显著主观评价且无推广词 |
