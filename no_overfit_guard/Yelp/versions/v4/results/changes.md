# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负面失望/服务账单/平庸与正面体验价值簇，用语篇极性、模式与感叹结构。；PrecisionSurgeon: 收紧三个问题LF的负面守卫与混评边界，对高冲突服务LF同时给删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_service` | PrecisionSurgeon | 删除收益为正且混评误报多，直接删除候选 |
| 新增 | `lf_pattern_neg_faint_praise` | CoverageSynthesizer | 负面：识别平庸、不值与不再回访这类温和差评模式 |
| 新增 | `lf_lex_neg_letdown_final` | CoverageSynthesizer | 负面：失望词与负面尾段加权，补褒贬混合转负样本 |
| 新增 | `lf_structural_pos_exclaim_return` | CoverageSynthesizer | 正面：多感叹号叠加正向词密度，区别于负面抱怨语气 |
| 新增 | `lf_lex_neg_service_billing` | CoverageSynthesizer | 负面：服务、沟通和账单投诉词叠加 told/charged 叙事线索 |
