# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准商业零售与财务、体育赛事与球队、科技产品、国际灾害冲突残差；PrecisionSurgeon: 三个LF均保留并收紧边界：商业动作、科技财报、卫星触发

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_game_recap` | CoverageSynthesizer | 体育：比分+胜负/教练签约双模式，覆盖赛事与球队人事簇 |
| 新增 | `lf_tech_product_internet` | CoverageSynthesizer | 科技：微软/Linux/游戏机等产品与数码/网络组合，覆盖科技残差 |
| 新增 | `lf_world_disaster_conflict` | CoverageSynthesizer | 国际：伤亡/灾害/冲突双高信号，覆盖灾害与军事残差簇 |
| 新增 | `lf_biz_retail_consumer` | CoverageSynthesizer | 商业：零售/假日购物/消费信心组合，覆盖零售残差簇 |
| 新增 | `lf_biz_finance_distress` | CoverageSynthesizer | 商业：破产/股价/投资者等财务困境多信号，覆盖企业财务簇 |
