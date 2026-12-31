# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准non-spam残差：品牌闲聊、怀疑短反应、长辩论、购买咨询无价格；辅1条价格清单/短链垃圾。；PrecisionSurgeon: lf_channel_promotion 的判定范围过宽，在转述语境中误伤正常评论；建议放宽触发条件，并提供删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | 有投票覆盖仅2条且全错，删除后分数立即提升，覆盖面极小 |
| 新增 | `lf_price_listing_or_shortlink_query` | CoverageSynthesizer | 价格清单+购买站/折扣码，或bit.ly带?=前缀链，判垃圾 |
| 新增 | `lf_brand_topic_casual` | CoverageSynthesizer | 汽车/平板品牌闲聊+口语线索且无推广符号，判非垃圾 |
| 新增 | `lf_skeptical_disbelief_reaction` | CoverageSynthesizer | 短句怀疑/惊讶反应（really/for real等），排除链接与数字 |
| 新增 | `lf_purchase_advice_no_price` | CoverageSynthesizer | 求推荐/该买哪个类咨询，排除价格、链接与代码，判非垃圾 |
