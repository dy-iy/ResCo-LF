# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 聚焦ham残差：笑声闲聊、语篇正词、第一人称更新、否定问句、非正式俚语；均带垃圾守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_discourse_lexicon_balance` | CoverageSynthesizer | 语篇正词≥2且无推广词，覆盖非正式长文本 |
| 新增 | `lf_ham_informal_style_no_promo` | CoverageSynthesizer | 非标准拼写/笑声/表情+个人代词，长度≥30投ham |
| 新增 | `lf_ham_personal_pronoun_update` | CoverageSynthesizer | 第一人称+第二人称/社交线索，无推广投ham |
| 新增 | `lf_ham_informal_neg_question` | CoverageSynthesizer | 否定缩写或含ask等个人问句，排除推广 |
