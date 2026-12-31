# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准性别贬损、男性限制、主妇角色及非性别比较与非性别歧视报道，采用精准正则与结构模式。；PrecisionSurgeon: 修正两个LF边界：MKR主题LF增加辱骂/物化守卫，免责LF仅限群体刻板泛化。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_nonsexist_mkr_topic` | PrecisionSurgeon | 补充辱骂与物化女性语境守卫，防止压掉性别歧视 |
| 新增 | `lf_sexist_male_prescription` | CoverageSynthesizer | 针对限制男性言行资格或要求男性必须保护女性的性别角色论。 |
| 新增 | `lf_sexist_domestic_role` | CoverageSynthesizer | 针对要求妻子留家育儿、不工作或承担家务的性别分工言论。 |
| 新增 | `lf_nonsexist_gender_comparison` | CoverageSynthesizer | 针对女性与男性同等能力或应受平等待遇的比较式表达。 |
