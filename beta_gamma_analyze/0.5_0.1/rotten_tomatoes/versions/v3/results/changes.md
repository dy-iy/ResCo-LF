# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 强化负面残差覆盖，聚焦转折低能量与工艺短板；正面补足风格与角色研究。；PrecisionSurgeon: 三LF删除均掉分，改为收紧边界：对冲与让步、否定范围、非评价性用法。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_negative_critical_pan` | PrecisionSurgeon | awful/terrible 仅在评价性表语位置触发，排除习语与事件名词 |
| 新增 | `lf_neg_meandering_lexicon` | CoverageSynthesizer | 负面：转折/低能量/陈词滥调净分，覆盖最大残差簇 |
| 新增 | `lf_pos_style_craft_lexicon` | CoverageSynthesizer | 正面：风格与工艺褒义词净分，含否定过滤 |
| 新增 | `lf_neg_understated_dismissal` | CoverageSynthesizer | 负面：轻描淡写与贬抑结构，覆盖簇1 |
| 新增 | `lf_neg_craft_shortfall_pattern` | CoverageSynthesizer | 负面：剧本表演节奏结局短板的显式模式 |
