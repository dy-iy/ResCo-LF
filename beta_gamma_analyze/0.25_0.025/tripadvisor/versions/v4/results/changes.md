# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 残差：负面混合长评、服务崩、退订语；正面长混合与n't簇；3条加权净极性+2条短语；PrecisionSurgeon: 收紧三个负向LF：加正评主导守卫、修词边界、删裸星级模式

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_discourse_balance` | MicroRepair | 加入否定转折守卫并提高正负差阈值 |
| 新增 | `lf_neg_discourse_balance` | CoverageSynthesizer | 负面混合长评：转折后尾段加权净极性，否定短语加罚 |
| 新增 | `lf_pos_verdict_phrases` | CoverageSynthesizer | 正面结论短语：如家/超出预期/愿再来，补n't簇 |
| 新增 | `lf_neg_verdict_phrases` | CoverageSynthesizer | 负面明确结论语：不推荐/不再来/不值/最大错误 |
