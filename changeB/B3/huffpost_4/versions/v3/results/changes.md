# v1 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准World落后类3条、Business与Sci/Tech各1条，采用多信号组合与净词频模式。；PrecisionSurgeon: 三项均收紧边界守卫，保留覆盖不删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_business_enterprise_lex` | CoverageSynthesizer | Business：企业/就业/财务多词共现，排除体育与世界冲突语境。 |
| 新增 | `lf_tech_science_cluster` | CoverageSynthesizer | Sci/Tech：科技品牌与科学词共现，覆盖古人类/大脑及网络平台。 |
| 新增 | `lf_world_geopol_broad` | CoverageSynthesizer | World：地缘政治/核军/领导人多信号组合，兼顾朝韩与外交。 |
