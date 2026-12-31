# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准性别歧视泛化/刻板印象/荡妇羞辱与未歧视支持性讨论、短赞，3+2范式互补；PrecisionSurgeon: 三LF补贬损/暴力/概括守卫与边界收紧，修bitch复数正则并删过宽触发

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 扩复数贬称、忽视指令与贬损搭配，冲突例改弃权 |
| 修改 | `lf_not_sexist_conversational_she` | PrecisionSurgeon | 扩贬损/暴力/概括守卫，删除过宽date触发 |
| 新增 | `lf_not_sexist_short_supportive` | CoverageSynthesizer | 类0残差：短表扬/赞同短句且含辱称则弃权 |
| 新增 | `lf_sexist_female_stereotype_tropes` | CoverageSynthesizer | 类1：鳄鱼泪/女性逻辑/厨房三明治等刻板套路 |
| 新增 | `lf_sexist_universal_women_derogation` | CoverageSynthesizer | 类1：全称概括女性+贬损谓词，命中残差簇0/1 |
