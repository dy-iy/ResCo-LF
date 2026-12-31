# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖Business/SciTech落后类及World/Sports残差子簇，采用多范式互补规则。；PrecisionSurgeon: 三LF精度偏低但删除均负收益，统一收紧边界：财务/公司语境守卫、歧义运动词加语境、satellite/scientists 需科技语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sports_game_vocabulary` | PrecisionSurgeon | 剔除rebound/penalty歧义词，保留词需运动语境 |
| 新增 | `lf_new_tech_web_digital_services` | CoverageSynthesizer | Sci/Tech：网络服务、用户、终端词群计分，兼顾HTML标题线索 |
| 新增 | `lf_new_business_corporate_terms` | CoverageSynthesizer | Business：企业并购、财报与市场术语组合计分，排除体育语境 |
| 新增 | `lf_new_sports_injury_roster` | CoverageSynthesizer | Sports：Sports Network来源标识加伤停、手术、名单交易词群 |
| 新增 | `lf_new_business_market_movement` | CoverageSynthesizer | Business：油价、股指、涨跌动词与财报指标组合，覆盖市场波动报道 |
