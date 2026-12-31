# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负面残差短评与正面工艺/推荐簇；3条负向模式与净极性，2条正向平衡词典。；PrecisionSurgeon: 收紧正负词典的否定/转折/条件守卫，剥离负面词非评价用法。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_negative_critical_pan` | PrecisionSurgeon | 删除无益；将 awful/terrible 限定为影片评价框架。 |
| 新增 | `lf_pos_craft_praise_balance` | CoverageSynthesizer | 正面：工艺、人物研究与细腻处理夸赞，平衡负向词。 |
| 新增 | `lf_neg_contrast_balance` | CoverageSynthesizer | 负面：净负向词典，转折后与末段加权，覆盖弱负评。 |
| 新增 | `lf_neg_contrast_clause_pattern` | CoverageSynthesizer | 负面：转折后负向子句、勉强褒奖与未成事短语。 |
| 新增 | `lf_pos_affect_recommend` | CoverageSynthesizer | 正面：情绪推荐与值得观看短语，否定上下文降权。 |
