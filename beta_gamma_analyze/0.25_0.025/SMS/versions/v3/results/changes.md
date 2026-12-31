# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 聚焦ham：占位符、个人短聊、问候及净极性，辅以长数字促销spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_personal_ham` | CoverageSynthesizer | 短消息含第一/二人称或请求且无推广，补ham短聊。 |
| 新增 | `lf_personal_net_ham` | CoverageSynthesizer | 个人口语词净分高且无垃圾词，覆盖ham簇1/0。 |
| 新增 | `lf_promo_digit_spam` | CoverageSynthesizer | 长文本含长数字与促销动作，补spam长消息。 |
| 新增 | `lf_placeholder_ham` | CoverageSynthesizer | HTML占位符且无推广词，精准补ham残差簇0。 |
| 新增 | `lf_greeting_ham` | CoverageSynthesizer | 含问候语且无推广词，覆盖ham问候簇。 |
