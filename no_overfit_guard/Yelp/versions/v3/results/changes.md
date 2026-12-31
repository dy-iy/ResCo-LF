# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面召回：转折后负面收束、后悔比较、投诉叙事；辅以正面短评与暖词总结。；PrecisionSurgeon: 删正向服务LF（删后涨分）；对正向员工清洁与正向回访LF加否定、回溯及自认负面守卫，移除中性短语并收紧门槛。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_lex_pos_staff_clean` | PrecisionSurgeon | 移除中性customer service，加否定/回溯/负面结论守卫并提高净胜门槛 |
| 新增 | `lf_lex_neg_turn_final` | CoverageSynthesizer | 瞄准负面残差：长评论转折后/末段负面净分占优 |
| 新增 | `lf_short_positive_praise` | CoverageSynthesizer | 正面短评残差：短文本纯褒扬且无否定词时投正 |
| 新增 | `lf_pattern_neg_incident` | CoverageSynthesizer | 负面残差：被拒绝/被忽视/等位等投诉叙事结构 |
| 新增 | `lf_lex_neg_regret_compare` | CoverageSynthesizer | 负面残差：后悔/替代选择/不再来等比较与收束表达 |
