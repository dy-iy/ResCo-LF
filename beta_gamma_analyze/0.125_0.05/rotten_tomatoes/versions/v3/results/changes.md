# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负类残差：转折后负向、too much/doesn't失败、剧本工艺乏力；正类推荐与工艺赞美；PrecisionSurgeon: 收紧三LF否定、转折与混合评价边界，保留高覆盖

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_too_much_fail` | CoverageSynthesizer | 显式失败与过度表达模式，补负类pattern空白 |
| 新增 | `lf_neg_post_contrast_lexicon` | CoverageSynthesizer | 转折词后负向加权，覆盖负类长句转折残差 |
| 新增 | `lf_pos_craft_style_lexicon` | CoverageSynthesizer | 工艺/风格/娱乐正向净分，抓正类散点赞美 |
| 新增 | `lf_neg_script_craft_critique` | CoverageSynthesizer | 剧本/表演/幽默邻近负面品质，抓工艺批评负类 |
| 新增 | `lf_pos_recommend_endorse` | CoverageSynthesizer | must see/worth/recommend显式推荐，提正类召回 |
