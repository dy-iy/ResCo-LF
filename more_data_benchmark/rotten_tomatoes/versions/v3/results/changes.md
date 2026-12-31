# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负面瞄准批评与dismissal残差，正面瞄准工艺与推荐表达；3条负向、2条正向互补；PrecisionSurgeon: 三LF加泛化语境守卫收紧边界，均保留不删

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_dismiss_sentiment` | CoverageSynthesizer | 负面：否定或贬义线索净极性，并对文本后35%的结论部分加权 |
| 新增 | `lf_pos_craft_lexicon` | CoverageSynthesizer | 正面：工艺褒义净分，对转折词后片段及尾部加权 |
| 新增 | `lf_neg_dismissal_pattern` | CoverageSynthesizer | 负面：to forget、too much、misses the mark、waste of 等dismissal短语 |
| 新增 | `lf_neg_craft_critique` | CoverageSynthesizer | 负面：剧本、表演、节奏搭配贬义词，且不含否定；另含片长抱怨 |
| 新增 | `lf_pos_recommend_pattern` | CoverageSynthesizer | 正面：推荐句与 worth a look、strong piece of work 等评价 |
