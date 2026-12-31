# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 覆盖非垃圾短评闲聊(笑声/假设意愿/话题)及两类垃圾(间接搜索推广、混淆短链)

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_obfuscated_link_spam` | CoverageSynthesizer | 混淆短链(dot/bit.ly/异常TLD/箭头或链接指令)判定垃圾 |
| 新增 | `lf_topic_chatter_neutral` | CoverageSynthesizer | 围绕车辆/数码参数的中性闲聊，无推广线索即非垃圾 |
| 新增 | `lf_casual_laughter_chat` | CoverageSynthesizer | 非垃圾短评含笑声/表情且无链接赠品，覆盖闲聊残差 |
| 新增 | `lf_indirect_search_promo` | CoverageSynthesizer | 无链接但引导搜索/官网，配引号产品名或见证语气=垃圾 |
| 新增 | `lf_hypothetical_desire` | CoverageSynthesizer | 表达假设意愿/想象的非垃圾评论，排除推广与链接 |
