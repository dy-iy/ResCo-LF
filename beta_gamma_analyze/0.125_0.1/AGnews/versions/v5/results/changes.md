# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 3条商业+世界/科技语篇平衡，覆盖高管变动、油价、外交灾情、网络服务；PrecisionSurgeon: 收紧三个LF的财务与政治语境守卫，减少跨领域误判

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_world_affairs_balance` | CoverageSynthesizer | 世界事务词净占优覆盖外交与灾情两子簇，排除商业体育科技 |
| 新增 | `lf_business_market_balance` | CoverageSynthesizer | 商业金融词净占优且竞争类词少时至2，补商业通用子簇 |
| 新增 | `lf_scitech_web_services` | CoverageSynthesizer | 网络服务/手机/数字媒体线索占优且科技锚点存在时至3 |
| 新增 | `lf_business_oil_prices` | CoverageSynthesizer | 瞄准商业油价与能源供需子簇，排除袭击战争语境 |
| 新增 | `lf_business_exec_leadership` | CoverageSynthesizer | 瞄准商业高管辞职/任命子簇，需公司语境，排除科技品牌与体育 |
