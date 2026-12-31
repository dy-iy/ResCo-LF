# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补ham日常闲聊/活动短句与spam账户积分、长数字推广；PrecisionSurgeon: 收紧链接推广LF：要求显式URL/短码与明确促销或CTA组合，去除过宽单词触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_long_numeric_call` | CoverageSynthesizer | 长文多数字含拨打回复领取指令，判spam |
| 新增 | `lf_ham_casual_short` | CoverageSynthesizer | 短篇含闲聊词+人称且无推广词，判ham |
| 新增 | `lf_spam_account_billing` | CoverageSynthesizer | 账户积分/账单续费/退订短码等付费推广，判spam |
| 新增 | `lf_ham_chat_markers` | CoverageSynthesizer | 短信体缩写与聊天标记≥2且无推广，判ham |
| 新增 | `lf_ham_everyday_activity` | CoverageSynthesizer | 日常去向/刚做某事且无推广线索，判ham |
