# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 残差覆盖：负面失败/否定/贬义词库，正面工艺与合格好评模式；PrecisionSurgeon: 收紧正面词典否定与转折，修复受众诉求误触发，移除空泛褒奖副词并加负面尾句守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_craft_balance` | CoverageSynthesizer | 正面：工艺/优雅/大胆等高泛化质量词净分，后段加权 |
| 新增 | `lf_neg_fail_constructions` | CoverageSynthesizer | 负面：doesn't work/fails to/precious little/to forget 等失败话术 |
| 新增 | `lf_pos_qualified_works` | CoverageSynthesizer | 正面：easy to watch/worth a look/deserves a look/oozes |
| 新增 | `lf_neg_lex_balance_tail` | CoverageSynthesizer | 负面：贬义词净分，否定反转识别，尾段转折加权 |
| 新增 | `lf_neg_negation_quality` | CoverageSynthesizer | 负面：isn't/can't/never+质量词与no laughs/no point |
