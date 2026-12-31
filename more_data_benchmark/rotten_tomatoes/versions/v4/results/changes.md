# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮覆盖负面“不够/未达标”与陈词滥调簇，正面用否定翻转与趣味词表，兼顾两类召回。；PrecisionSurgeon: 收紧正负词典的否定与转折边界，修复纯否定词误计，保留正情感覆盖

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_audience_appeal` | PrecisionSurgeon | 仅取转折主干，过滤mildly等弱化、假设讽刺及后置负面词，减少误报。 |
| 修改 | `lf_neg_dismiss_sentiment` | PrecisionSurgeon | 剔除纯否定词，改为窗口否定判断正负词，避免can't/won't等非评价词误判负面。 |
| 新增 | `lf_neg_triteness_lexicon` | CoverageSynthesizer | 平庸陈词、单薄乏味词表结合后段加权净分→负面 |
| 新增 | `lf_neg_not_enough_quite` | CoverageSynthesizer | 瞄准not…enough、never/doesn't quite等未达标否定表达→负面 |
| 新增 | `lf_pos_negation_flip` | CoverageSynthesizer | 识别从不乏味、不会失望、难以不被感动等否定翻转→正面 |
