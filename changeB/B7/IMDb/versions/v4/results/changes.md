# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类残差(失望/弃片/崩坏反转)与正类享受推荐；3neg+2pos尾部加权净极性；PrecisionSurgeon: 收紧三项LF边界：加否定、转折与结尾净情感守卫，过滤条件/举例语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 补充否定、转折与结尾净情感守卫，过滤举例/条件语境。 |
| 新增 | `lf_pos_tail_enjoyment_lex` | CoverageSynthesizer | 正类残差：尾部享受与推荐词典，要求净正且尾部不翻转 |
| 新增 | `lf_pos_watch_recommendation` | CoverageSynthesizer | 正类：面向观众的劝看推荐结构，尾部排除强负判决 |
| 新增 | `lf_neg_tail_balanced_lex` | CoverageSynthesizer | 负类残差：全片加尾段净极性词典，覆盖失望型长评 |
| 新增 | `lf_neg_avoid_verdict` | CoverageSynthesizer | 负类：弃片、不该被拍、白花钱等判决式否定结构 |
| 新增 | `lf_neg_promise_reversal` | CoverageSynthesizer | 负类：开头尚可但崩坏、永不回勇的承诺反转模式 |
