# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦World/Business/SciTech残差子簇，词典净分+冲突/地理模式补召回。；PrecisionSurgeon: 仅收紧三LF边界：赛事加政治/科技守卫，运动词加商业/科技/政治守卫，外交词加财经/体育守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_diplomacy` | PrecisionSurgeon | 外交词加财经与体育语境守卫，防经济政治稿误判 |
| 修改 | `lf_sports_play` | PrecisionSurgeon | 运动词加商业/政治/科技语境及强比赛信号守卫，防比喻误触 |
| 新增 | `lf_world_geo_lexicon` | CoverageSynthesizer | World残差：地缘冲突词净分，命中2+或强词投票0。 |
