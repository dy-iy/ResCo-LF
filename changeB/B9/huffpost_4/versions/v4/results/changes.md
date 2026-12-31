# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准World/Business残差子簇，以事件+权威、领袖外交、职场建议、消费市场及体育明星高光模式补召回。；PrecisionSurgeon: 三LF删除均降分，全部保留并收紧：科技加商业/体育守卫，赛事加科技/政治守卫，世界加科技/商业/体育排除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_tech_platform_and_science` | PrecisionSurgeon | 加商业/体育语境守卫，去humans裸匹配，避业务稿误判科技 |
| 修改 | `lf_world_authority_unrest` | PrecisionSurgeon | 加科技/商业/体育排除，去amid等弱词，收紧冲突边界 |
| 新增 | `lf_sports_star_highlight` | CoverageSynthesizer | Sports残差：球星/扣篮/高光词配赛事词，覆盖花絮式体育 |
| 新增 | `lf_world_incident_authority` | CoverageSynthesizer | World残差：灾难/死亡事件叠加官方权威词，提升国际突发覆盖 |
| 新增 | `lf_world_leaders_diplomacy` | CoverageSynthesizer | World残差：领袖+地缘/外交词共现，覆盖峰会与朝鲜等报道 |
| 新增 | `lf_business_consumer_market` | CoverageSynthesizer | Business残差：消费营销/税务/雇佣/监管多词，避开科技与体育 |
| 新增 | `lf_business_workplace_advice` | CoverageSynthesizer | Business残差：职场管理/求职建议多词共现，覆盖软文式商业 |
