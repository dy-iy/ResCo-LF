# v4 → v5

本轮决策：新增 LF。JointAgent: 新增3条非垃圾（时间戳/笑声/粗口玩笑）和2条垃圾（折扣码/混淆域名）规则。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_obfuscated_domain_bait` | JointAgent | 混淆(dot)域名、短链或裸域名加诱导词，覆盖垃圾。 |
| 新增 | `lf_laughter_chat_lex` | JointAgent | 笑声/情绪闲聊词加对话框架，排除推广，覆盖非垃圾。 |
| 新增 | `lf_discount_code_offer` | JointAgent | 折扣码/限时优惠/免费竞拍，覆盖垃圾广告。 |
| 新增 | `lf_timestamp_commentary` | JointAgent | 含时间戳并带评论/反应词，排除推广链接，覆盖非垃圾。 |
