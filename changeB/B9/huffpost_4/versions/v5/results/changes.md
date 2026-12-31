# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准Business/World主要残差，兼顾Sci/Tech与Sports媒体视频；采用组合关键词、职业网络、国际事件与地球科学模式。；PrecisionSurgeon: 收紧三个LF边界：科技平台补商业词守卫并修正化石/古老误触；赛事LF增政治、灾难、网络语境守卫；公司LF避开科技与体育机构语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_companies` | PrecisionSurgeon | CEO/创业者遇科技公司或体育机构语境且无财报股权类词则弃权 |
| 新增 | `lf_world_country_incident_lex` | CoverageSynthesizer | World国家/地区+冲突权威事件互补，覆盖朝鲜、难民等残差。 |
| 新增 | `lf_business_broad_lexicon` | CoverageSynthesizer | Business泛化词干与出行、零售、餐饮互补，高精度强词优先。 |
| 新增 | `lf_sports_media_highlight` | CoverageSynthesizer | Sports体育媒体/集锦/视频子簇，排除电子游戏语境。 |
| 新增 | `lf_science_earth_history` | CoverageSynthesizer | Sci/Tech考古、化石、基因与地球生命科学子簇。 |
| 新增 | `lf_business_career_networking` | CoverageSynthesizer | Business职业网络/求职/职场建议残留子簇，短语+双词组合。 |
