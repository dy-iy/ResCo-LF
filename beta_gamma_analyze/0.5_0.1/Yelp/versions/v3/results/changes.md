# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类瞄准先扬后抑混合负面、中庸淡赞与多维摩擦线索栈；正类瞄准暖心员工背书与无转折净正向好评。；PrecisionSurgeon: 仅对三支高精确率 LF 做外科修改：补充否定/转折/替代推荐保护条件，收紧语义条件，不建议删除

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 加入否定词翻转与强负面词，要求尾部确实正向 |
| 新增 | `lf_pos_contrast_free_net_positive` | CoverageSynthesizer | 无转折无负面词且正向线索达阈，瞄准温和好评正类 |
| 新增 | `lf_neg_lukewarm_mediocre` | CoverageSynthesizer | just ok/not impressed等中庸淡赞判负，覆盖温吞负面簇 |
| 新增 | `lf_neg_friction_cue_stack` | CoverageSynthesizer | 等待/员工/被告知/金钱多维线索栈+负面锚，精准判负 |
| 新增 | `lf_neg_tail_verdict_balance` | CoverageSynthesizer | 长评尾部加权负向净判定，覆盖先扬后抑混合负面 |
