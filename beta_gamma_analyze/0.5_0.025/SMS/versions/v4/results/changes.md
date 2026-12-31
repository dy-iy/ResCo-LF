# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 聚焦ham残差：非正式闲聊、状态计划、情感支持，另补性暗示长号spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_premium_sexual_number_spam` | CoverageSynthesizer | 长数字串叠加性暗示/聊天邀约词，补漏spam残差。 |
| 新增 | `lf_personal_affection_balance_ham` | CoverageSynthesizer | 覆盖ham个人情感与闲聊词，排除推广词，提高长尾ham召回。 |
| 新增 | `lf_status_plan_ham` | CoverageSynthesizer | 覆盖状态/计划类ham，要求无数字与推广词，降低误报。 |
| 新增 | `lf_informal_chat_access_ham` | CoverageSynthesizer | 覆盖ur/ya等非正式闲聊ham，排除性暗示和推广线索。 |
| 新增 | `lf_emotional_support_ham` | CoverageSynthesizer | 覆盖情感支持类ham，强情感短语或双情绪词触发。 |
