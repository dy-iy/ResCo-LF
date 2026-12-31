# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 聚焦non-spam残差：命名断言/否定纠正/经验陈述/评价对比；补搜索引流spam

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_search_obfuscated_promo_spam` | CoverageSynthesizer | 域名dot混淆或谷歌搜索+金钱/内幕暗示判spam |
| 新增 | `lf_owner_experience_non_spam` | CoverageSynthesizer | 第一人称拥有/使用经历陈述判non-spam，排除链接与促销词 |
| 新增 | `lf_negation_correction_non_spam` | CoverageSynthesizer | 短句否定/纠正（no…、does not、same here）判non-spam |
| 新增 | `lf_identification_assertion_non_spam` | CoverageSynthesizer | 以It's/That's开头并含描述词的命名断言，排除链接与赠品词 |
| 新增 | `lf_evaluative_contrast_lexicon_non_spam` | CoverageSynthesizer | 转折词+≥2评价词，转折后加权的情感对比判non-spam |
