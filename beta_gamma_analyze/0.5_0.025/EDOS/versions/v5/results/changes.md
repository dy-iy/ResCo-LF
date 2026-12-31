# v3 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 残差覆盖：1类泛化贬损、物化与交易化女性；0类非性别脏话与性别议题讨论问句。；PrecisionSurgeon: 暴力LF加处方式约束并排除习语；约会0 LF加刻板印象守卫；URL LF补遮蔽辱词与贬损身体词

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补遮蔽辱词、hooker/slag及带贬损修饰的身体部位词，保持高精度 |
| 新增 | `lf_new_not_sexist_nongendered_profanity` | CoverageSynthesizer | 0类无性别指向脏话吐槽：有粗口但无女称冒犯 |
| 新增 | `lf_new_sexist_resource_hypergamy` | CoverageSynthesizer | 1类交易化刻板：女性图钱/图身份/免费索取/chad |
| 新增 | `lf_new_not_sexist_gender_discussion_cue` | CoverageSynthesizer | 0类性别议题讨论/问句，无辱称与泛化贬损即判中性 |
| 新增 | `lf_new_sexist_dehumanizing_metaphor` | CoverageSynthesizer | 1类物化：女性=动物/物品/过期品，非人化隐喻 |
