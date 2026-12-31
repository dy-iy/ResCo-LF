# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮瞄准Business长文本与消费/交易子簇，辅以World伤亡事故与Sci/Tech平台及博物馆子簇；采用净词频与问句结构加权。；PrecisionSurgeon: 外交词过宽误伤商业/科技；赛事词被政治科技语境误触；商业词典需在科技语境下退让

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_diplomacy` | PrecisionSurgeon | 删去parliament/ambassador等歧义词，仅留强外交信号并排除财经科技语境 |
| 新增 | `lf_business_opinion_long_lex` | CoverageSynthesizer | 瞄准Business经济评论长文本，结合问句/第一人称与长度加权。 |
| 新增 | `lf_scitech_platform_culture_lex` | CoverageSynthesizer | 瞄准Sci/Tech社交平台与博物馆远古子簇，净词频加体育伤亡惩罚。 |
| 新增 | `lf_world_casualty_auth_pattern` | CoverageSynthesizer | 瞄准World伤亡事故子簇， casualties 与官方/执法线索共现。 |
| 新增 | `lf_business_consumer_prices_lex` | CoverageSynthesizer | 瞄准Business消费价格零售子簇，用净词频并惩罚体育科技伤亡词。 |
