# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准Neg服务/期待落空与Pos暖评短评子簇，采用尾部加权词典、多线索累积与短文本多面向范式。；PrecisionSurgeon: 收紧三个LF的正负边界，补充否定、转折与整体负向守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_return` | PrecisionSurgeon | 排除过去/未竟/怀疑与反讽条件式好评触发 |
| 新增 | `lf_pos_warm_lexicon_balance` | CoverageSynthesizer | Pos暖评词典净正分，覆盖友好服务、美味与回访意愿。 |
| 新增 | `lf_neg_multi_cue_cumulative` | CoverageSynthesizer | Neg多线索累积：回访拒绝、服务摩擦、质量/价格抱怨并现即判负。 |
| 新增 | `lf_neg_tail_lexicon_balance` | CoverageSynthesizer | Neg长文本尾部加权净负分，覆盖褒贬混合与转折后抱怨。 |
| 新增 | `lf_pos_short_multi_aspect` | CoverageSynthesizer | Pos短评多面向：短文本中至少三个正面词且无负面词。 |
