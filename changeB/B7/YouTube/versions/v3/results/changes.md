# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准spam的check/互推长文/社交链接与ham的怀旧时间/问候短评，采用模式与结构边界。；PrecisionSurgeon: 收紧 lf_video_opinion 的推广与互动引流排除条件，保留正常评价覆盖。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 补充“like this comment”式互动引流与“sub me”缩写排除 |
| 新增 | `lf_checkout_imperative_promo` | CoverageSynthesizer | 覆盖check out加自我/链接的引流，避开单用check。 |
| 新增 | `lf_engagement_begging_plea` | CoverageSynthesizer | 长文首人称请求点赞/订阅/给机会，识别乞求互动。 |
| 新增 | `lf_greeting_interjection_ham` | CoverageSynthesizer | 短问候/惊叹词（hi/wow/yay）无推广线索，判ham。 |
