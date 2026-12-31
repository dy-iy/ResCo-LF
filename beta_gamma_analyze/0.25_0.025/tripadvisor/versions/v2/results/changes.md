# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对负面预算/陈旧房与正面位置价值簇，新增净极性、设施与故障模式规则。；PrecisionSurgeon: 三项均保留并收紧边界：为否定推荐加餐饮/正向强化守卫，为正推荐加后接否定守卫，为员工好评加整体拒绝守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommend_or_return` | PrecisionSurgeon | 排除 recommend not/avoid 等否定后接误判 |
| 新增 | `lf_pos_lexicon_net` | CoverageSynthesizer | 正面长文净极性，后段加权覆盖位置、清洁与舒适综合好评。 |
| 新增 | `lf_neg_lexicon_net` | CoverageSynthesizer | 负面长文净极性，后段加权覆盖误导、脏乱与极差体验。 |
| 新增 | `lf_neg_tired_room` | CoverageSynthesizer | 瞄准预算/陈旧房间簇：小、旧、磨损与设施差净负面。 |
| 新增 | `lf_neg_service_failure` | CoverageSynthesizer | 服务故障模式：无热水、空调坏、乱收费、投诉无回应。 |
