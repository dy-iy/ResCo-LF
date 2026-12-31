# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 主攻ham残差：占位符红包、闲聊词表、短个人笔记、致歉亲昵；附一条计费通知spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_short_personal_note` | CoverageSynthesizer | 短句含人称+口语动作词、无链接与短号码投ham |
| 新增 | `lf_ham_placeholder_redacted` | CoverageSynthesizer | 含被替换号码占位符且无推广线索的私人短信投ham |
| 新增 | `lf_ham_chat_lexicon` | CoverageSynthesizer | 短文本含2个以上口语闲聊词且无推广词投ham |
| 新增 | `lf_ham_affection_apology` | CoverageSynthesizer | 含致歉/问候/亲昵短语且无链接号码的私人情感短信投ham |
| 新增 | `lf_spam_charge_notice` | CoverageSynthesizer | 计费/续费+渠道+金额+娱乐类词共现投spam |
