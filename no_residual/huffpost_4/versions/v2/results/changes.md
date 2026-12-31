# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 本轮补足World与Business召回：新增地缘政治、灾害、市场消费、职场领导力及互联网科技五类互补LF。；PrecisionSurgeon: 三项均保留并加语境守卫：赛事/运动词遇政治、经济或科技语境弃权，外交词遇经济或体育语境弃权。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_business_market_consumer` | CoverageSynthesizer | 瞄准Business，市场消费词加权减其他领域线索。 |
| 新增 | `lf_tech_internet_platform` | CoverageSynthesizer | 瞄准Sci/Tech，网络平台/软件/数据类词双命中。 |
| 新增 | `lf_world_disaster` | CoverageSynthesizer | 瞄准World，灾害词与伤亡/救援词共现才投票。 |
| 新增 | `lf_world_geopolitics` | CoverageSynthesizer | 瞄准World，双命中政府/选举/外交/冲突类泛化词。 |
| 新增 | `lf_business_workplace` | CoverageSynthesizer | 瞄准Business，职场管理/雇佣/领导力词双命中。 |
