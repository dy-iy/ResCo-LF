# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 覆盖负面混合期待/平庸/质量问题与正面短评及长文尾段，采用模式+尾段加权词典。；PrecisionSurgeon: 三处均负删除收益，保留并做通用语境守卫与否定感知收紧

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_endweighted_lex` | CoverageSynthesizer | 负面：长文尾段与转折后负面词加权，覆盖混合差评 |
| 新增 | `lf_neg_mixed_expectation` | CoverageSynthesizer | 负面：混合好评但最终失望、平庸、不回购等转折表达 |
| 新增 | `lf_pos_endweighted_lex` | CoverageSynthesizer | 正面：尾段强正面与推荐表达加权，覆盖长文好评 |
| 新增 | `lf_neg_food_service_failure` | CoverageSynthesizer | 负面：餐品/服务硬故障短语，覆盖订单与质量残差 |
| 新增 | `lf_pos_short_superlative` | CoverageSynthesizer | 正面：短评强肯定与best/ever等最高级表达 |
