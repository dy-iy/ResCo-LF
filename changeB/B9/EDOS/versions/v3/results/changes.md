# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮补充三类性歧义泛化与暴力贬损，并新增非性歧义理性讨论/建议规则，覆盖残差簇。；PrecisionSurgeon: 收紧URL/引文“非歧视”LF的语境守卫；零效性别角色LF直接删除

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | URL+女性词不等于非歧视，补贬损/复数辱称/“忽略女性”等守卫 |
| 修改 | `lf_not_sexist_citation_context` | PrecisionSurgeon | “引用”不等于非歧视，补贬损+女性、群体贬抑、暴力威胁守卫 |
| 新增 | `lf_sexist_desire_stereotype` | CoverageSynthesizer | 瞄准性歧义簇2：女性欲望/浅薄刻板，排除平等权利表述。 |
| 新增 | `lf_sexist_women_negative_claims` | CoverageSynthesizer | 瞄准性歧义簇0：女性负面概括与量化断言，排除否定/转述。 |
| 新增 | `lf_not_sexist_advice_no_insult` | CoverageSynthesizer | 瞄准非性歧义簇2：短建议/回复含女性词且无辱称。 |
