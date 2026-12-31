# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补ham残差：占位符/短确认/第一人称闲聊/know询问；1条补付费与铃声链接spam

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_short_ack_confirm` | CoverageSynthesizer | 短文本含ok/got/da确认语且无推广/数字，投ham |
| 新增 | `lf_spam_premium_or_ringtone` | CoverageSynthesizer | 付费按分钟/090号码/铃声链接/官方声明式spam |
| 新增 | `lf_ham_casual_first_person` | CoverageSynthesizer | 第一人称加日常动词的私人叙事短句，排除引流词 |
| 新增 | `lf_ham_placeholder_ctx` | CoverageSynthesizer | 含&lt;/&gt;占位符短信多为ham，排除推广与数字 |
| 新增 | `lf_ham_know_question` | CoverageSynthesizer | 含know与人称代词的私人询问，排除推广/数字 |
