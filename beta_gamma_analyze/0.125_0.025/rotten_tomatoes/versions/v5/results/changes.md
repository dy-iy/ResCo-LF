# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面残差(讽刺贬损/直斥/弱尾)，半数以上瞄准类0，配否定翻转与暖赞正类。；PrecisionSurgeon: 对三个正向LF补充否定、转折与限定语境守卫，收紧误伤边界，均保留。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_acclaim_pattern` | PrecisionSurgeon | 识别否定前缀及后文强负向信号，单个褒义词不再直接判正。 |
| 新增 | `lf_pos_warm_endorsement_lexicon` | CoverageSynthesizer | 正类暖赞净词表，带否定上下文过滤，瞄准'完美捕捉/振奋'类正评 |
| 新增 | `lf_neg_lexicon_tail_v2` | CoverageSynthesizer | 负面净词表+后半段加权，捕捉短评直斥与弱尾评价 |
| 新增 | `lf_neg_sarcastic_backhanded` | CoverageSynthesizer | 讽刺反话式贬损：例行公事、质疑续映、no life of its own、毒舌夸奖 |
| 新增 | `lf_neg_explicit_pan_phrase` | CoverageSynthesizer | 显式差评短语：本片糟糕/不值一看/浪费时间/不想再看 |
