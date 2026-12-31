# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差：占位符+随意对话、纯确认、第一人称叙事、正向净词和个人问句，排除推广/URL/长号码。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_lexicon_balance` | CoverageSynthesizer | 正向生活词>=2且无商业推广词，净词平衡投ham。 |
| 新增 | `lf_anonymized_placeholder_ham` | CoverageSynthesizer | 匿名占位符+随意对话，排除推广词/URL/长号码，覆盖ham残差。 |
| 新增 | `lf_personal_question_no_promo_ham` | CoverageSynthesizer | 含问号+个人代词/安排词且无推广/URL/长号码，投ham。 |
