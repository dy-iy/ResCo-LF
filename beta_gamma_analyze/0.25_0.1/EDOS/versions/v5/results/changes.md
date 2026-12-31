# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖非性别歧视的中性讨论/脏话无性别指向，及女性群体贬损、道德规训等子簇。；PrecisionSurgeon: 收紧社区词触发、暴力语境守卫与URL误判排除

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 扩展侮辱与刻板模式，避免仅凭女性词判0 |
| 修改 | `lf_sexist_ideology_objectification` | PrecisionSurgeon | 社区词不再单独判正，需与贬损/物化搭配 |
| 新增 | `lf_rs_not_sexist_profanity_nogender` | CoverageSynthesizer | 脏话但无性别词，覆盖非性别歧视的脏话噪声簇。 |
| 新增 | `lf_rs_sexist_female_morality_policing` | CoverageSynthesizer | 女性道德角色规训或贬低女性存在，覆盖角色道德子簇。 |
| 新增 | `lf_rs_sexist_women_group_generalization` | CoverageSynthesizer | 女性群体本质化贬损或男性优越比较，覆盖性别歧视概括子簇。 |
