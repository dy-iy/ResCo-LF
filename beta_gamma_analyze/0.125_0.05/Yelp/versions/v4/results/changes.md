# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类残差：等待超时、混合长文、粗鲁服务、价格不值、期待落空；以词典净平衡为主；PrecisionSurgeon: 删除加权LF，收紧话语与服务LF的否定/转折守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_discourse` | PrecisionSurgeon | 混评中后段强否定与否定返店应压制早期正词 |
| 新增 | `lf_neg_mixed_tail_balance` | CoverageSynthesizer | 长文本混合评论净负平衡，尾部加权 |
| 新增 | `lf_neg_wait_delay_pattern` | CoverageSynthesizer | 补等待超时子簇：时长+等待叙述+负面结局 |
| 新增 | `lf_neg_value_money_lexicon` | CoverageSynthesizer | 价格价值抱怨：不值、宰客、隐藏收费 |
| 新增 | `lf_neg_staff_treatment_balance` | CoverageSynthesizer | 补粗鲁员工子簇：服务态度净负平衡 |
