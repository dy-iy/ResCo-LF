# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 覆盖性歧视残差：偏好否定、能力贬低、角色刻板；非歧视：署名引语与反歧视反问。；PrecisionSurgeon: 收紧lf_sexist_disclaimer：仅匹配复数女性群体指称，避免单数特定个体误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_add_sexist_ability_denial` | CoverageSynthesizer | 性歧视类：女性无法驾驶/烹饪等能力贬低刻板印象 |
| 新增 | `lf_add_nonsexist_attributed_quote` | CoverageSynthesizer | 非歧视类：引号+署名或转述的性别引语，排除贬损词 |
