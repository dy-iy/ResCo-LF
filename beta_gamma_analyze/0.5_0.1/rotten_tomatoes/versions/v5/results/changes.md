# v3 → v5

本轮决策：新增 LF。CoverageSynthesizer: 补足负类召回：新增转折净极性、断联/严词负则，及正类温暖/趣味规则，避开已有LF。；PrecisionSurgeon: 收紧情感词否定/转折/比较与假设语境，修复误报并保留覆盖。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_contrast_turn_lexicon` | CoverageSynthesizer | 负类：转折后负向词加权净分，捕捉but/yet后失望。 |
| 新增 | `lf_pos_fun_delight_pattern` | CoverageSynthesizer | 正类：fun/entertaining等趣味模式，带否定过滤。 |
| 新增 | `lf_neg_harsh_quality_pattern` | CoverageSynthesizer | 负类：强烈贬损质量词，覆盖明确差评。 |
| 新增 | `lf_pos_warm_craft_balance` | CoverageSynthesizer | 正类：温暖/智慧/动人等净极性与尾部加权。 |
| 新增 | `lf_neg_disconnect_boredom_pattern` | CoverageSynthesizer | 负类：断联、无聊、不投入的语用模式。 |
