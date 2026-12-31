# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补ham残差：占位符、简短确认、第一人称闲聊、日常寒暄；补一条账单类spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_casual_ack_ham` | CoverageSynthesizer | 短句含ok/yeah/got/da等确认词，无推广链接时判ham |
| 新增 | `lf_billing_msg_spam` | CoverageSynthesizer | 账单/服务声明或已扣费通知，判spam |
| 新增 | `lf_placeholder_num_ham` | CoverageSynthesizer | 含&lt;#&gt;等人的数字占位符，且无促销链接时判ham |
| 新增 | `lf_first_person_casual_ham` | CoverageSynthesizer | 第一人称+日常动词/地点，排除付费聊天与促销词后判ham |
| 新增 | `lf_personal_routine_ham` | CoverageSynthesizer | 日常寒暄/行程短语且无链接与中奖词时判ham |
