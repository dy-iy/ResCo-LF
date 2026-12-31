# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham的ya短确认、情感叙事、随意否定残差子簇，并补成人付费引流spam

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_adult_premium_spam` | CoverageSynthesizer | 成人词与付费号码/网址/min同现，补高费引流spam |
| 新增 | `lf_casual_negation_ham` | CoverageSynthesizer | 口语否定/just/know与第一人称共现，补长尾ham |
| 新增 | `lf_ya_short_affirm_ham` | CoverageSynthesizer | 覆盖ya/yes等短确认及ready安排，排除号码与推广词 |
| 新增 | `lf_personal_emotion_ham` | CoverageSynthesizer | 情感词+第一人称+关系词，覆盖个人叙事ham |
