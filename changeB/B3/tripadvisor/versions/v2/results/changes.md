# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 针对负面预算/陈旧房与正面位置价值簇，新增净极性、设施与故障模式规则。；PrecisionSurgeon: 三项均保留并收紧边界：为否定推荐加餐饮/正向强化守卫，为正推荐加后接否定守卫，为员工好评加整体拒绝守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_lexicon_net` | CoverageSynthesizer | 正面长文净极性，后段加权覆盖位置、清洁与舒适综合好评。 |
| 新增 | `lf_neg_lexicon_net` | CoverageSynthesizer | 负面长文净极性，后段加权覆盖误导、脏乱与极差体验。 |
| 新增 | `lf_neg_tired_room` | CoverageSynthesizer | 瞄准预算/陈旧房间簇：小、旧、磨损与设施差净负面。 |
