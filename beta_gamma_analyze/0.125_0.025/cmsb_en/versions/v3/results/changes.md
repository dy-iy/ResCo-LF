# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮覆盖性别角色规训、能力贬低、群体泛化三类性别歧视残差，并用引语格言与追星吐槽覆盖非歧视残差。；PrecisionSurgeon: 收紧两条规则的边界：免责转折需指向女性群体概括；带链接非歧视需识别含链接的性别概括与请求转折。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_nonsexist_link_women_topic` | PrecisionSurgeon | 统一弯引号并补充带链接的性别概括、排斥与免责转折守卫，冲突时弃权 |
| 新增 | `lf_new_sexist_competence_dismissal` | CoverageSynthesizer | 瞄准sexist能力贬低子簇：女性不懂体育/驾驶/领导。 |
| 新增 | `lf_new_sexist_role_prescription` | CoverageSynthesizer | 瞄准sexist角色规训子簇：妻子应留家/做饭育儿。 |
| 新增 | `lf_new_sexist_attitude_lexicon` | CoverageSynthesizer | 净极性覆盖sexist对女性的负面特质与群体泛化。 |
| 新增 | `lf_new_nonsexist_hashtag_named_rant` | CoverageSynthesizer | 非歧视残差：带话题标签吐槽具体个人而非女性群体。 |
