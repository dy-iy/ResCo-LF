# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负面/正面残差簇：转折尾部净极性、第一人称失望、混合正向背书、质量缺陷词典。；PrecisionSurgeon: 三LF删分均为负，保留并加否定/疑问守卫收紧边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_lexicon_long` | PrecisionSurgeon | 负面词遇not/less/never等否定不计，去假阳 |
| 新增 | `lf_neg_tail_reversal_lex` | CoverageSynthesizer | 负面残差簇2：先褒后贬，转折后负向加权净极性。 |
| 新增 | `lf_neg_quality_defect_lex` | CoverageSynthesizer | 负面残差簇1：剧情/表演/制作缺陷词典组合。 |
| 新增 | `lf_pos_tail_endorse_lex` | CoverageSynthesizer | 正面残差簇0/1：尾部褒义加权，净正且够线索。 |
| 新增 | `lf_neg_first_person_frustration` | CoverageSynthesizer | 负面残差簇0：第一人称失望/浪费/劝退短语。 |
