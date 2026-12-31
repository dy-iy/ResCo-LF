# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 聚焦spam残差：裸链接域名、订阅点赞指令、商品价格、CHECK OUT第三方引流、付费调研与推广密度。；PrecisionSurgeon: 收紧怀旧LF的否定守卫，拦截“check my music”类软推广，年份条件需配上下文，并规避点赞诱导冲突。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_promo_density_balance_spam` | CoverageSynthesizer | 推广词密度高于真实讨论词时判spam |
| 新增 | `lf_url_domain_bare_spam` | CoverageSynthesizer | 识别裸URL及.com/.co.uk/空格混淆域名引流 |
| 新增 | `lf_subscribe_like_cta_spam` | CoverageSynthesizer | 覆盖订阅/点赞互换CTAs及站内视频引流 |
