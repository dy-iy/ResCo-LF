# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖性骚扰偏好、女性负面概括、MKR语境、身高自述与反歧视批评；兼顾两类。；PrecisionSurgeon: 收紧两LF边界：修个体侮辱误判性别语境，限定否认句仅群体泛化/刻板线索判1

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_nonsexist_individual_insult` | PrecisionSurgeon | 补woman及厨房/妆扮等性别刻板词守卫，避免把性别侮辱误判为非歧视 |
| 新增 | `lf_sexist_preference_aversion` | CoverageSynthesizer | 瞄准以否定吸引或偏好排斥女性为性别贬损的子簇。 |
| 新增 | `lf_sexist_gender_trait_claim` | CoverageSynthesizer | 瞄准把负面特质概括到整个性别群体的表述并用否定标签加权。 |
| 新增 | `lf_nonsexist_height_gender_selfdesc` | CoverageSynthesizer | 瞄准身高体型与女性自述的中性讨论，排除贬损和规范警察。 |
| 新增 | `lf_nonsexist_sexism_critique` | CoverageSynthesizer | 瞄准对性别歧视的批评、举报或反对表达，避免否认式转折。 |
