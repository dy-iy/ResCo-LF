# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类服务态度/账单与终段判决残差，混用lexicon_balance与模式规则，兼顾正类终段肯定与忠诚复购。；PrecisionSurgeon: 三个高覆盖LF加负面强守卫，收紧局部/双重否定误触。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 加整体强负面守卫与转折后负面抑制，防局部正词误判。 |
| 修改 | `lf_pos_positive_narrative` | PrecisionSurgeon | 加尾部/全局强负面守卫，防负面叙事被前段正词拉高。 |
| 新增 | `lf_pos_final_affirm_lexicon` | CoverageSynthesizer | 正类终段肯定，容忍小瑕疵但净正向 |
| 新增 | `lf_neg_staff_attitude_balance` | CoverageSynthesizer | 负类服务态度与等候/忽视，终段加权净负 |
| 新增 | `lf_pos_loyal_repeat_pattern` | CoverageSynthesizer | 复购忠诚与常客赞语模式，覆盖正类老客 |
| 新增 | `lf_neg_billing_policy_pattern` | CoverageSynthesizer | 账单/退款/政策争议模式，补齐负类账单残差 |
| 新增 | `lf_neg_final_verdict_shift` | CoverageSynthesizer | 长文转折后最终否定判决，覆盖先扬后抑 |
