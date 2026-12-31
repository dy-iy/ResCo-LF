# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差短对话、占位符与问候簇，辅以spam计费铃声规则。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_low_signal_ham` | CoverageSynthesizer | 无数字无链接的短低信号回复含ok/know等，判ham。 |
| 新增 | `lf_billing_ringtone_spam` | CoverageSynthesizer | 计费短信含铃声/续费/网址/回复等多重信号判spam。 |
| 新增 | `lf_entity_placeholder_ham` | CoverageSynthesizer | 含&lt;#&gt;数字占位符且无推广链接的短信多为ham。 |
| 新增 | `lf_personal_chit_ham` | CoverageSynthesizer | 短对话且含第一人称/闲聊词、无号码链接，判ham。 |
| 新增 | `lf_greeting_goodwill_ham` | CoverageSynthesizer | 问候祝福短语且无中奖/免费/短码，判ham。 |
