# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准0类通用粗口/中性正向/元讨论，与1类刻板概括/嘲弄角色，补足双类残差；PrecisionSurgeon: 收紧三LF边界：暴力威胁需带威胁立场并排报道/被动，去人性化限直接谓语，discussion去滥词并扩展负面词

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sexist_violent_threat_female` | PrecisionSurgeon | 暴力词须有威胁立场且排除报道/被动/讨论语境 |
| 新增 | `lf_new_class0_generic_profanity` | CoverageSynthesizer | 0类：非性别指向的粗口、骂人帖判0，排除女性辱称及女性相关贬低 |
| 新增 | `lf_new_class1_stereotype_generalization` | CoverageSynthesizer | 1类：概括女性群体带有贬损特质（如slutty/emotional/attention等）的刻板断言 |
| 新增 | `lf_new_class1_gendered_mockery_roles` | CoverageSynthesizer | 1类：性别化嘲弄类比喻（如 like a girl）与女性角色限制、从属化断言 |
| 新增 | `lf_new_class0_positive_women_lexicon` | CoverageSynthesizer | 0类：肯定、赞扬女性的中性转述，无常辱称与刻板贬低时判0 |
