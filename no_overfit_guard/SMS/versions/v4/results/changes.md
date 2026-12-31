# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准ham日常闲聊、电话协调残差，用问句/口语/缩写/个人语境规则，并补spam引流。；PrecisionSurgeon: 收紧免费与链接推广触发条件，强化聊天标记前置垃圾语境过滤，避免误伤日常联系与安排。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_ham_chat_markers` | PrecisionSurgeon | 前置拦截现金短码服务消息等垃圾语境，保留真实聊天标记 |
| 新增 | `lf_ham_lex_balance` | CoverageSynthesizer | 口语词净分高且短文本，无推广词投ham |
| 新增 | `lf_spam_adult_premium_web` | CoverageSynthesizer | 成人/短码/网址复合引流模式投spam |
| 新增 | `lf_ham_casual_question` | CoverageSynthesizer | 覆盖日常问句子簇，问答寒暄且无推广数字投ham |
| 新增 | `lf_ham_personal_phone_message` | CoverageSynthesizer | 个人约电话/留言协调且无推广投ham |
