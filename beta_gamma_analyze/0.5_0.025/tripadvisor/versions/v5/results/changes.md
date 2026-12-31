# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮瞄准negative残差：失望净极性、期待不符、缺设施、转折后负面、服务态度。；PrecisionSurgeon: 三个 LF 均为删减会降分（负 delta），因此全部做边界收紧：价值类要求强负向线索与正面词比例达标，去掉 charge 等噪声词；正向词典补全词形、加重负面与尾段权重；否定信号提高门槛并加正面语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 负面词补词形与盗窃/异味/高价词，负面及尾段权重加重 |
| 修改 | `lf_neg_negation_signals` | PrecisionSurgeon | 弱模式限具体动宾，需更强证据且正面语境占优时弃权 |
| 新增 | `lf_neg_disappointment_net` | CoverageSynthesizer | 负面词净极性且后35%加权，覆盖失望类残差 |
| 新增 | `lf_neg_service_attitude_pat` | MicroRepair | 邻接/否定守卫+整体好评阈值，排除no extra charge |
