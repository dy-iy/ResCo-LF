# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负面残差：失望/噪声设施/预订收费；3条净极性+模式+结构警告。；PrecisionSurgeon: 价值抱怨LF加语境守卫；正词典去重并加入尾段否定感知；推荐LF补staying away与整体负向守卫，另附删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 去掉repeated great location计分，尾段做否定感知，recommend avoiding计负，补musty/tired等房间负面 |
| 新增 | `lf_lb_neg_disappointment_tail` | CoverageSynthesizer | 负面长文本：失望与性价比词，转折后加权 |
| 新增 | `lf_structural_negative_warning` | CoverageSynthesizer | 负面：劝退警告与后悔改订的结构信号 |
| 新增 | `lf_lb_neg_booking_value_tail` | CoverageSynthesizer | 负面：重复预订/收费/补偿/不诚实，尾部加权 |
| 新增 | `lf_neg_pattern_expectation_mismatch` | CoverageSynthesizer | 负面：期望落差与不值短语模式 |
