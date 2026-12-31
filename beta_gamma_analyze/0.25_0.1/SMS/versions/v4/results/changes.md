# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差簇：情感叙事、关怀祝福、简短闲聊与隐私支持，辅以成人推广spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_short_casual_no_promo` | CoverageSynthesizer | ham短闲聊口语词，排除号码链接促销词 |
| 新增 | `lf_spam_adult_promo` | CoverageSynthesizer | spam成人色情推广需伴随拨打/计费/号码 |
| 新增 | `lf_ham_personal_emotion_narrative` | CoverageSynthesizer | ham第一人称情感叙事，排除长数字与推广线索 |
| 新增 | `lf_ham_gud_care_culture` | CoverageSynthesizer | ham日常关怀祝福与gud/睡眠文化词 |
| 新增 | `lf_ham_affection_wellwish` | CoverageSynthesizer | ham情感祝福与关怀词共现，且排除推广/付费线索 |
