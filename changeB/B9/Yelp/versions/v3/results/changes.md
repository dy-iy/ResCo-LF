# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类瞄准混合失望、平庸、价高质低残差；正类瞄准短评密集赞扬与长评正向叙事；3条词典平衡+2条模式互补。；PrecisionSurgeon: 三条问题LF均因删后降分，全部做边界收紧的modify：补提示性负向线索与比较/结构化评分守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 加入星号分配守卫，处理否定、比较语境，并补入waste等负向词 |
| 新增 | `lf_pos_short_dense_praise` | CoverageSynthesizer | 正类：短评无转折否定且含≥2正向词（或极短单正向词）判1 |
| 新增 | `lf_neg_tepid_mediocrity` | CoverageSynthesizer | 负类：平庸失望簇（just ok/mediocre/nothing special），无强正推时判0 |
| 新增 | `lf_pos_positive_narrative` | CoverageSynthesizer | 正类：长评正向叙事，正向词≥3且净分与尾段均正面判1 |
| 新增 | `lf_neg_price_value_complaint` | CoverageSynthesizer | 负类：价高质低簇，overpriced/not worth money/rip off，规避否定 |
| 新增 | `lf_neg_mixed_verdict_balance` | CoverageSynthesizer | 负类：长评褒贬混合但含not worth/never again等终局否定，尾段加权判0 |
