# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对sexist低召回，新增侮辱女性、角色偏见、反女权否认类规则；并补两例非性别歧视中性论述与反虐待规则。；PrecisionSurgeon: 收紧非歧视标签误判：给话题标签LF补性别贬损守卫，给免责LF限定群体概括语境

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_nonsexist_hashtag_banter` | PrecisionSurgeon | 补群体贬损、拒听/不信任女性等守卫，减少把性别歧视帖判为非歧视 |
| 新增 | `lf_new_sexist_notsexist_feminist_hostility` | CoverageSynthesizer | 覆盖sexist：否认歧视后转折及反女权敌意、sorry ladies。 |
| 新增 | `lf_new_nonsexist_reasoned_no_gender` | CoverageSynthesizer | 覆盖non-sexist：无性别词、含理性推论标记且无辱骂的中性陈述。 |
| 新增 | `lf_new_sexist_women_unfunny_neg` | CoverageSynthesizer | 覆盖sexist：否定女性幽默/能力/开车等泛化贬低。 |
| 新增 | `lf_new_nonsexist_respect_anti_mistreat` | CoverageSynthesizer | 覆盖non-sexist：明确反对虐待、要求尊重及平等权利。 |
