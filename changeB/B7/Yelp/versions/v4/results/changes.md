# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对负面平庸/态度/结账与正面食物质量/热情，3负面2正面，词典平衡与结构模式互补；PrecisionSurgeon: 三LF删则降分，保留并为过宽正向/否决/尾部负向增加通用否定与让步守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 补让步/否定与尾部负向守卫，正例须尾部支撑 |
| 修改 | `lf_neg_dismissal_pattern` | PrecisionSurgeon | 排除can't recommend…enough及单品回避，否决需针对整体 |
| 新增 | `lf_pos_food_quality_balance` | CoverageSynthesizer | 正面食物质量净赞压过小瑕疵，加权词典判1 |
| 新增 | `lf_neg_mediocre_balance` | CoverageSynthesizer | 覆盖负面‘平庸/一般’中性评价子簇，词典平衡判0 |
| 新增 | `lf_neg_final_verdict_lex` | CoverageSynthesizer | 瞄准负面结尾终极否定与结账/服务投诉子簇 |
| 新增 | `lf_neg_attitude_clean_pattern` | CoverageSynthesizer | 覆盖服务态度/卫生/乱收费，结构模式判0 |
| 新增 | `lf_pos_exclaim_enthusiasm` | CoverageSynthesizer | 正面高感叹热情+多正词，结构模式判1 |
