# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差：占位符闲聊、第一人称短聊、问候、无推广短文本四条ham，加一条费率短码spam结构。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_personal_chitchat_ham` | CoverageSynthesizer | 短文本含两个以上第一人称闲聊线索且无引流词，投ham。 |
| 新增 | `lf_premium_rate_spam` | CoverageSynthesizer | 短码090开头、按分钟计费、回复短码或www+计费词，投spam。 |
| 新增 | `lf_short_no_promo_ham` | CoverageSynthesizer | 短文本无URL/长数字/推广/色情引流词且有对话线索，投ham。 |
| 新增 | `lf_greeting_wellwish_ham` | CoverageSynthesizer | 问候与感谢类短句无免费/链接/长号码，投ham。 |
| 新增 | `lf_placeholder_chat_ham` | CoverageSynthesizer | 占位符或lt/gt与口语词共现且无推广线索，投ham。 |
