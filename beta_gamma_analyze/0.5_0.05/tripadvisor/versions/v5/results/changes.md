# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 全部瞄准negative残差：否定赞美、期望落差、性价比/星级、预订房型不符及净极性词典。；PrecisionSurgeon: 收紧价值抱怨与否定赞美误触发，正向词典增加负向语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 增加强负向词与无空调等语境守卫，抑制误报 |
| 修改 | `lf_neg_value_standard_complaint` | PrecisionSurgeon | 排除否定价格、附加项抱怨，整体正面时弃权 |
| 新增 | `lf_neg_negated_praise_context` | CoverageSynthesizer | 瞄准否定赞美残差：not good/clean/helpful等带负面语境 |
| 新增 | `lf_neg_reservation_mismatch` | CoverageSynthesizer | 瞄准预订/房型不符残差：丢预订、超售、错房、重复扣费 |
| 新增 | `lf_neg_lexicon_balance_v2` | CoverageSynthesizer | 负面净极性词典+后段加权，覆盖多主题长评负面 |
