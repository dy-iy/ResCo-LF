# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类残差主诉与期望落差、反转差评，正类补娱乐与演技工艺赞美；3负2正，以语篇净极性+短语模式。；PrecisionSurgeon: 三条LF均保留并收紧边界：负向LF加尾部正向守卫；正向短语LF排除否定、转述、条件与反转；正向尾部LF补充负向词和整体负向守卫并提高阈值。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_verdict_phrase` | PrecisionSurgeon | 排除否定、转述引用、条件可能和后续反转，避免误判负评 |
| 新增 | `lf_neg_sentiment_lexicon` | CoverageSynthesizer | 负类：全篇净负词计数+后段加权，覆盖失望/平庸长评 |
| 新增 | `lf_neg_overrated_didnt_enjoy` | CoverageSynthesizer | 负类：overrated/不推荐/不合口味等明确差评短语 |
| 新增 | `lf_pos_craft_praise_pattern` | CoverageSynthesizer | 正类：演技/剧情等具体工艺赞美搭配，覆盖混合好评 |
| 新增 | `lf_pos_entertainment_lexicon` | MicroRepair | 过滤他片推荐、演员褒义、轻度修饰与否定语境，并扩充贬义线索。 |
