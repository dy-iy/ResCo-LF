# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 覆盖Business零售/债务市场、Sports得分叙事、World灾害伤亡、SciTech硬件标准；PrecisionSurgeon: 三LF删除均亏分，全部保留并收紧：去ticker与股市场词、限卫星语境、加产品/财务守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_scoring_narrative` | CoverageSynthesizer | Sports得分/教练/赛事叙事，排除视频游戏 |
| 新增 | `lf_tech_digital_hardware` | CoverageSynthesizer | SciTech硬件/标准/网络，金融词主导则弃权 |
| 新增 | `lf_business_retail_consumer` | CoverageSynthesizer | Business零售消费与价格线索，排除纯体育科技 |
| 新增 | `lf_world_disaster_casualty` | CoverageSynthesizer | World灾害伤亡与官方信源，覆盖人道危机 |
| 新增 | `lf_business_market_debt` | CoverageSynthesizer | Business破产债务与股价波动，排除收购类过拟合词 |
