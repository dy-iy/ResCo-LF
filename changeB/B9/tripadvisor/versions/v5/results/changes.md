# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面残差：预订纠纷、设施状况、期望落差、盗失安全、净极性尾段加权；PrecisionSurgeon: 收紧食物负面触发窗与正向修饰守卫，扩展pos_lex强负短语，给结论判定加否定守卫或删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 高覆盖有价值；扩展强负短语拦截被正向词淹没的负评 |
| 删除 | `lf_neg_conclusion_verdict` | PrecisionSurgeon | delete_delta_q为正且误伤多，删除略涨分 |
| 修改 | `lf_neg_food_buffet` | PrecisionSurgeon | 窗口过宽误伤正向强评；加正向前缀/期待叙述守卫并缩窗 |
| 新增 | `lf_neg_booking_problem` | CoverageSynthesizer | 负面类：预订、确认或扣费失败短语，覆盖预订纠纷残差 |
| 新增 | `lf_neg_theft_unsafe_structural` | CoverageSynthesizer | 负面类：盗失或不安全的结构，使用强线索或双弱线索 |
| 新增 | `lf_neg_lexicon_balance_net` | CoverageSynthesizer | 负面类：语篇净极性+尾段加权，处理正词夹负的长评 |
| 新增 | `lf_neg_expectation_gap_lex` | MicroRepair | 提高强负面词阈值，并加入整体正面词与硬负面词分层守卫，减少局部否定误伤。 |
| 新增 | `lf_neg_property_condition_lex` | CoverageSynthesizer | 负面类：房间脏损、陈旧等物理线索，需多条不同线索 |
