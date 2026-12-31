# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 打底负类残差(工艺失败/否定褒扬/翻炒旧料)与正类让步收束、野心新鲜感；PrecisionSurgeon: 三条均保留并收紧：去歧义词、加否定/反事实/贬低比较守卫、修正尾部重复计数

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_craft_failure_balance` | CoverageSynthesizer | 工艺失败词净分压过赞美即判负，先剔除否定褒扬 |
| 新增 | `lf_pos_ambition_vision_balance` | CoverageSynthesizer | 野心/新鲜/情感共鸣词净分判正，兼顾主题型长评 |
| 新增 | `lf_neg_negated_praise_pattern` | CoverageSynthesizer | 否定褒扬与‘不过尔尔’模式，覆盖模糊短差评 |
| 新增 | `lf_pos_concessive_resolution` | CoverageSynthesizer | but/despite 后正面收束判正，排除否定尾句 |
| 新增 | `lf_neg_derivative_rehash_pattern` | CoverageSynthesizer | 翻炒旧作/公式化/毁经典短语直接判负 |
