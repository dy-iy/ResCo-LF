# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准诈骗收入/佣金招募子簇与正常销售/行政子簇；3条诈骗+2条正常，采用词典平衡、结构与模式三范式。；PrecisionSurgeon: 收紧三个高误报LF：职务套话需叠加诈骗线索，公司简介需模板密度，团队文化加排除守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_non_scam_team_culture_lex` | PrecisionSurgeon | 加公司简介与数据录入等守卫，需实质信号 |
| 新增 | `lf_scam_income_scheme_lex_balance` | CoverageSynthesizer | 诈骗收入骗局子簇：在家赚大钱、无限收入、生活方式承诺，尾部加权 |
| 新增 | `lf_scam_hype_no_requirements_struct` | CoverageSynthesizer | 诈骗招募结构：套话/入会宣传密集且几乎无正式职责资格要求 |
