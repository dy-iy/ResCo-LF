# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负类明确否定、失误与尾部加权，正类温情工艺与让步反思模式；PrecisionSurgeon: 三个LF的delete_delta_q均为负，故全部保留并收紧边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_acclaim_pattern` | PrecisionSurgeon | 删除truly/genuinely强化词并加否定与负面语境守卫，压制单双命中 |
| 修改 | `lf_neg_dismissal_pattern` | PrecisionSurgeon | 增加never/rarely+负面词与never gets too的正面翻转守卫 |
| 新增 | `lf_neg_miss_copout_pattern` | CoverageSynthesizer | 负类：失误、失败、名不副实结构 |
| 新增 | `lf_pos_warmth_craft_lexicon` | CoverageSynthesizer | 正类：温情与工艺赞美词典，含否定过滤 |
| 新增 | `lf_neg_no_redeeming_waste` | CoverageSynthesizer | 负类：明确无价值/浪费/不推荐短语 |
