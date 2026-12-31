# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类召回低：覆盖终段否定退货、服务投诉升级、价格期望落差、抵制拒付及正向食服价值。；PrecisionSurgeon: 三LF均保留主体：尾部/全文正向LF补否定与转折守卫，弃词LF防星数误伤；仅对删后涨分的词典LF追加删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 补充否定词前缀过滤与尾部负面词拦截，收紧触发条件。 |
| 修改 | `lf_pos_tail_glow` | PrecisionSurgeon | 删除会使分数下降，因此保留；补充否定词前缀过滤和尾部负面对比拦截。 |
| 新增 | `lf_neg_final_verdict_lex` | CoverageSynthesizer | 瞄准混合好评但终段否定退货的负类残差 |
| 新增 | `lf_neg_escalation_complaint_lex` | CoverageSynthesizer | 服务投诉升级：告知/电话/无回应等负类叙事 |
| 新增 | `lf_pos_food_service_value_lex` | CoverageSynthesizer | 补正向食服价值与短评肯定，提升正类覆盖 |
