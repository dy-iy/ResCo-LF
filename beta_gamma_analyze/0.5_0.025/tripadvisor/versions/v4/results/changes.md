# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负面残差：强负向、否定正向、价值不满、房间缺陷与转折尾部净负向，多用语篇净极性。；PrecisionSurgeon: 三LF均保留并收紧语境守卫，抑制正评误报。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_room_condition_lex` | PrecisionSurgeon | 排除评论讨论、否定及轻微语境，降低正评误伤。 |
| 新增 | `lf_neg_value_money_lex` | CoverageSynthesizer | 瞄准负面：性价比不满、不值、被宰等价值线索。 |
| 新增 | `lf_neg_strong_dissatisfaction_lex` | CoverageSynthesizer | 瞄准负面：强负向词与尾部加权，净负分达标才投0。 |
