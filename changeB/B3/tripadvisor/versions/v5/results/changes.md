# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类残差：混合评价尾部、否定极性、预订收费、失窃安全、卫生餐饮；PrecisionSurgeon: 收紧三个LF的否定/惯用语境守卫，保留高覆盖，避免误伤正向点评。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 补bad/outdated/no way等负向词，压掉正向尾巴误判 |
| 新增 | `lf_neg_service_billing_lex` | CoverageSynthesizer | 负类残差1：预订、收费、前台与投诉服务冲突 |
| 新增 | `lf_neg_negated_positive_lex` | CoverageSynthesizer | 负类残差：n't/not 否定积极词与显式否定短语 |
