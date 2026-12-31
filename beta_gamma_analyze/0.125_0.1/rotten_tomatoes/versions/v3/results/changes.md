# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补齐负面漏召回：贬损转折、话语净负、劝退模式；正面补推荐与工艺赞誉。；PrecisionSurgeon: 收紧三类正面LF的否定、转折与条件边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_discourse_net` | CoverageSynthesizer | 负面：转折后加权净负极性，补长句漏判 |
| 新增 | `lf_neg_hedged_dismissal` | CoverageSynthesizer | 负面：覆盖‘to forget/precious little/未到位’等贬损短语 |
| 新增 | `lf_pos_craft_grace` | CoverageSynthesizer | 正面：工艺/优雅/思想性赞誉，抑制负面词干扰 |
| 新增 | `lf_pos_worth_look` | CoverageSynthesizer | 正面：值得一看/推荐/不容错过等明确推荐 |
| 新增 | `lf_neg_recommendation_avoid` | CoverageSynthesizer | 负面：劝退/不值得/浪费钱时间等推荐否定 |
