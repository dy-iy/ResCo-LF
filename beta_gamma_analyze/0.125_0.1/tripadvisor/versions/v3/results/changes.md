# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮瞄准负面残差簇（房价性价比、星级落差、卫生、服务态度），用对比加权词库与精准模式提升负面召回。；PrecisionSurgeon: 三LF误伤多因整体负面语境中的局部好评，补强否定/负面语境守卫；低覆盖且删后涨分者给删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 加整体强负面守卫，避免负面长评中局部好评误判 |
| 修改 | `lf_positive_recommend_or_return` | PrecisionSurgeon | 加全文强负面否决，抑制负面语境中局部推荐语 |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 扩展通用负面词并加强负面权重与强负面否决 |
| 新增 | `lf_neg_contrast_lexicon` | CoverageSynthesizer | 对比加权净极性词库，捕捉长文本负面总体定调 |
| 新增 | `lf_neg_room_sanitation` | CoverageSynthesizer | 房间卫生与设施词库，加权覆盖脏乱差低分 |
