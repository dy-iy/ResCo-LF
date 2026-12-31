# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类残差：价格不值、员工态度、转折尾部净负、盗窃安全；以 lexicon_balance 为主；PrecisionSurgeon: pos LF加否定计负与强负面守卫；卫生LF改词边界并加修复/好评守卫；avoid LF排双重否定与-ing建议语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 否定式推荐、被否定的正面词计为负面，强负面抑制并剔除连锁品牌词共现 |
| 新增 | `lf_neg_staff_attitude_lex` | CoverageSynthesizer | 瞄准员工态度/业余服务子簇，态度词命中即判负 |
| 新增 | `lf_neg_theft_pattern` | CoverageSynthesizer | 盗窃/安全事件与极端 nightmare 模式，高置信负类 |
| 新增 | `lf_neg_overall_lexnet` | CoverageSynthesizer | 长文净极性：剥离否定短语并给尾部段加权，补负类低覆盖 |
| 新增 | `lf_neg_contrast_tail_net` | MicroRepair | 收紧：排除轻抱怨短语、提高负面差值阈值并加全文正面守卫 |
