# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准性歧视类的女性刻板、辱称、性别嘲讽框架，以及非歧视类的分析性话语与社媒无攻击结构。；PrecisionSurgeon: 收紧三个LF：URL与建议LF扩词加守卫；女性负面断言加特指/反讽守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_advice_no_insult` | PrecisionSurgeon | 扩展侮辱词并收紧建议触发，移除过宽Yes/No返回 |
| 新增 | `lf_new_sexist_slur_insult` | CoverageSynthesizer | 性歧视：贬义词+女性辱称及第二/第三人称指向。 |
| 新增 | `lf_new_not_sexist_social_media` | CoverageSynthesizer | 非性歧视：含URL/用户/话题标签且无性别攻击判0。 |
| 新增 | `lf_new_sexist_gender_mock` | CoverageSynthesizer | 性歧视：典型女性、像女孩、女性逻辑等嘲讽框架。 |
| 新增 | `lf_new_not_sexist_analytical` | CoverageSynthesizer | 非性歧视：无攻击时分析/讨论标记≥阈值判0。 |
