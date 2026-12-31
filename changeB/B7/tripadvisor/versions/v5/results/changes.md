# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负面残差:just ok/否定褒义/舒适/性价比;正面尾段总结;主用词典净分+尾部加权；PrecisionSurgeon: 收紧价值失望的局部否定，给正向LF加硬负否决，清理卫生LF弱中性触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_value_disappointment` | PrecisionSurgeon | 局部not worth误伤正面，改强拒斥/多信号阈值 |
| 修改 | `lf_neg_room_hygiene_lex` | PrecisionSurgeon | 去除中性触发并否定排除，要求硬负或累计弱负 |
| 新增 | `lf_neg_lukewarm_mixed_net` | CoverageSynthesizer | 负面残差簇:just ok/小型/问题词,尾部加权净负 |
