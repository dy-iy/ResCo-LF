# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 3条商业（高管任命/商品行情/金融词表）、1条体育统计、1条科技网络服务；PrecisionSurgeon: 收紧三类LF边界：消除子串误触、加业务语境守卫、移除宽泛体育词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 改用词边界匹配，避免mistake/designed等子串误触，nasdaq/nyse降为弱信号。 |
| 新增 | `lf_sports_stats_pattern` | CoverageSynthesizer | 体育比分统计模式，数字+技术统计+赛果共现 |
| 新增 | `lf_biz_finance_lexicon` | CoverageSynthesizer | 商业泛金融词表加权，多强词且排除体育科技 |
| 新增 | `lf_tech_web_services` | CoverageSynthesizer | 科技网络服务，在线/邮箱/网站/用户等多词共现 |
| 新增 | `lf_biz_market_commodity` | CoverageSynthesizer | 商业原油股价行情，商品词与涨跌动词共现 |
