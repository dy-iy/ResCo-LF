# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类补显性差评、工艺批评与严苛贬损；正类用暖意风格净极性及赞誉成语，均加权转折句。；PrecisionSurgeon: 三项LF收紧：受众词加否定/让步/反身守卫并附删除候选；正词平衡加对冲与转折折扣；赞誉型加前置否定与尾部负面守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_audience_appeal` | PrecisionSurgeon | 删掉即刻涨分且精度偏低，留作删除备选 |
| 新增 | `lf_pos_warmth_style_balance` | CoverageSynthesizer | 正类长评用暖意、幽默、风格与世界等线索做净极性，转折尾段加权。 |
| 新增 | `lf_neg_harsh_dismissal_pattern` | CoverageSynthesizer | 覆盖负类严苛贬损与夸张辱骂，如最差、愚蠢、无法观看，搭配影片名词。 |
| 新增 | `lf_neg_explicit_bad_quality` | CoverageSynthesizer | 瞄准负类显性差评短语，如不值得看、浪费、无自己生命、停止挑战。 |
| 新增 | `lf_neg_craft_lex_balance` | CoverageSynthesizer | 负类长评工艺批评净分，转折与尾段加权，识别乏味、老套、浅薄。 |
