# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 残差ham三簇：第一人称叙事、问候闲聊、社交事件、反思情绪；另补数字付费聊天垃圾。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_smalltalk_lexicon` | CoverageSynthesizer | 问候/祝福/闲聊正向词且零营销词，覆盖问候ham簇 |
| 新增 | `lf_spam_premium_chatline` | CoverageSynthesizer | 长数字码+多个成人聊天/约见关键词，覆盖spam残差簇 |
| 新增 | `lf_ham_social_event_chat` | CoverageSynthesizer | 社交称呼/约会/活动词且无推广信号，覆盖ham聊天簇 |
| 新增 | `lf_ham_first_person_narrative` | CoverageSynthesizer | 第一人称叙事+无网址/长数字/促销词，覆盖ham残差簇0 |
| 新增 | `lf_ham_reflective_feeling` | CoverageSynthesizer | 第一人称+情绪/思绪词且无推广，覆盖ham反思簇 |
