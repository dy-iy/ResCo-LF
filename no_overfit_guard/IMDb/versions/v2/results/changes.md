# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 覆盖长评净极性、明确劝退与工艺赞美、让步转折后积极结论，主攻双类低召回残差。；PrecisionSurgeon: 对三条高误伤LF做通用语境守卫与边界收紧

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_lex_neg_net_long` | CoverageSynthesizer | 长评语篇净极性：负词+尾段加权，覆盖负面残差簇。 |
| 新增 | `lf_pos_craft_praise_tail` | CoverageSynthesizer | 工艺/表演/推荐短语+尾段加权，高精度正面。 |
| 新增 | `lf_lex_pos_net_long` | CoverageSynthesizer | 长评正负净分：正词+尾段加权，补正面长评。 |
| 新增 | `lf_neg_warning_advice` | CoverageSynthesizer | 显式劝退/警告短语，高精度补负面边界。 |
| 新增 | `lf_pos_concession_but_recommend` | CoverageSynthesizer | 让步转折后积极结论，覆盖混合评价正面。 |
