# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮瞄准性别歧视泛化/交易刻板印象与女性贬损，及非歧视的随意脏话与性别讨论，新增5条互补LF。；PrecisionSurgeon: 三处修复：暴力LF加报道/习语守卫；约会LF去泛化并加物化/刻板守卫；URL LF补模糊辱骂/归因/身体贬损/反讽守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | URL LF漏掉模糊辱骂、女性归因、身体贬损与反讽，补守卫改弃权。 |
| 修改 | `lf_new_not_sexist_dating_advice` | PrecisionSurgeon | 约会LF因散布关系词误报0，删泛化词并加物化/刻板/身体贬损守卫。 |
| 新增 | `lf_new_sexist_female_trait_ascription` | CoverageSynthesizer | 覆盖非脏话式女性负面特质归因与能力贬低。 |
| 新增 | `lf_new_sexist_transactional_stereotype` | CoverageSynthesizer | 覆盖‘女性只想要钱/渣男/恨好男人’交易刻板子簇。 |
