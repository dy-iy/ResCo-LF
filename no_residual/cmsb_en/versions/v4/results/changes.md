# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 新增3条性别歧视模式与2条非歧视结构/权利词规则，覆盖落后两类召回。；PrecisionSurgeon: 三LF删不如修：补性别角色/贬损守卫，收紧否认转折与纪念日标签放行条件

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_nonsexist_womens_day` | PrecisionSurgeon | 取消无条件标签放行，扩充贬损与角色守卫词 |
| 修改 | `lf_nonsexist_no_women_day_tags` | PrecisionSurgeon | 加性别角色、否认歧视和反女权守卫；遇到贬损语境时改为弃权 |
| 新增 | `lf_nonsexist_no_gender_cues` | CoverageSynthesizer | 无性别群体/贬损/刻板线索的中性对话，判为非歧视。 |
| 新增 | `lf_sexist_gender_neg_balance` | CoverageSynthesizer | 性别群体词叠加否定/贬义线索，排除平权与跨性别比较语境。 |
| 新增 | `lf_sexist_callme_disclaimer` | CoverageSynthesizer | ‘Call me sexist/抱歉女士但’等伪装免责后的性别贬损。 |
