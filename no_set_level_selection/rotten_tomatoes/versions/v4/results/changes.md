# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 负类三路：让步转折、派生净负、敷衍结构；正类两路：余韵推荐与工艺净正词汇。；PrecisionSurgeon: 重点修复正负词典边界：补充否定/比较/转折/自娱守卫，保留核心LF并收紧误报。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_craft_affect_lexicon` | CoverageSynthesizer | 工艺与情感正向净分词汇，尾段加权，覆盖正类主簇 |
| 新增 | `lf_neg_dismissive_structure` | CoverageSynthesizer | “无自身生命/太忙于…/重炒”等跨事件敷衍结构 |
| 新增 | `lf_pos_lingering_endorsement` | CoverageSynthesizer | “留在心里/越想越喜欢/值得一看/别错过”余韵推荐 |
| 新增 | `lf_neg_derivative_lexicon` | CoverageSynthesizer | 派生/无新意词净负评分，尾段加权，攻负类主簇 |
| 新增 | `lf_neg_concession_collapse` | CoverageSynthesizer | 正面让步后转折到负面，覆盖“看似好实则空”子簇 |
