# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦性歧视负面群体评价、排斥偏好及非歧视良性提及；PrecisionSurgeon: 收紧女性倡导LF：将#adaywithoutwomen等话题标签改为需无攻击语境的守卫触发，避免被反女权贬损语境误判为0。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_nonsexist_women_advocacy` | PrecisionSurgeon | 隔离#adaywithoutwomen误伤，需无贬损语境才判0 |
| 新增 | `lf_new_sexist_activity_exclusion` | CoverageSynthesizer | 厌恶女性参与活动或限定女性角色 |
| 新增 | `lf_new_sexist_group_negative_predicate` | CoverageSynthesizer | 女性群体负面特质泛化与刻板印象断言 |
| 新增 | `lf_new_nonsexist_female_competence` | CoverageSynthesizer | 肯定女性能力、成就或中性选择 |
