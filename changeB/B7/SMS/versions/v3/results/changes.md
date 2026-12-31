# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差：占位符聊天、道歉/个人、口语虚词；辅以续费扣费与高端聊天spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_informal_discourse_ham` | CoverageSynthesizer | 口语虚词>=2且无链接短码时判ham |
| 新增 | `lf_premium_chat_spam` | CoverageSynthesizer | 0开头长码叠加聊天/通话招揽判spam |
| 新增 | `lf_placeholder_chat_ham` | CoverageSynthesizer | 含HTML占位符&lt;gt&gt;且无推广，判ham |
| 新增 | `lf_apology_personal_ham` | CoverageSynthesizer | 道歉/第一人称短句且无spam词，判ham |
| 新增 | `lf_billing_charge_spam` | CoverageSynthesizer | 续费/扣费词叠加金额或链接判spam |
