# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补足性歧视施暴合理化、厨房/顺从等级、厌女话语词汇，及政治新闻URL与支持性短对话非歧视类。；PrecisionSurgeon: 修复三个高价值LF的边界误报与漏判

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_ns_profanity_no_gender_target` | PrecisionSurgeon | 扩展女性贬称词表，增补暴力、刻板印象与女性逻辑守卫 |
| 新增 | `lf_ns_political_news_no_insult` | CoverageSynthesizer | 瞄准非歧视0类：政治新闻/URL提及且无性别侮辱或性别等级。 |
| 新增 | `lf_ns_supportive_short_conversation` | CoverageSynthesizer | 瞄准非歧视0类：短支持/约会建议/肯定回应且无性别贬损。 |
