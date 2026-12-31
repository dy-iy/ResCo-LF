# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻Negative召回：尾部加权词库、剧情工艺失败、避雷结论；兼顾Positive欠评佳作与情感共鸣；PrecisionSurgeon: 删除弱边界强评LF，负向词LF加剧情角色与正尾守卫，警告LF排否定/反问/比较误触

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_strong_review` | PrecisionSurgeon | 删除收益正且误伤多，难通用修复 |
| 新增 | `lf_neg_lexicon_tail_v2` | CoverageSynthesizer | 尾部加权净极性词库，覆盖长评失望与负面情绪 |
| 新增 | `lf_neg_tail_avoid_verdict` | CoverageSynthesizer | 尾部避雷/后悔/不推荐结论模式，精准负类 |
| 新增 | `lf_neg_plot_craft_lex` | CoverageSynthesizer | 瞄准剧情混乱/工艺失败词，补负类残差 |
| 新增 | `lf_pos_underrated_craft_lex` | CoverageSynthesizer | 瞄准被低估佳作与经典好评，补正类 |
