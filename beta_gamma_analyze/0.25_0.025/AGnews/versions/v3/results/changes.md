# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准Business落后类3条（金融/零售/公司事件），另覆盖Sports比赛报道与Sci/Tech数码产品。；PrecisionSurgeon: 收紧公司行动、科技计算、科学类触发边界，排除财经/立法及非航天卫星语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 移除交易所代码/通用词的过宽触发，排除军政takeover并需公司语境。 |
| 新增 | `lf_sports_game_report` | CoverageSynthesizer | 比赛得分/教练/赛季/球队多线索，覆盖Sports比赛簇。 |
| 新增 | `lf_scitech_digital_products` | CoverageSynthesizer | 微软/网络/游戏/手机/设备线索，覆盖Sci/Tech数码簇。 |
| 新增 | `lf_business_finance_lexicon` | CoverageSynthesizer | 商业金融强词双线索，覆盖股价/销售/破产等残差。 |
| 新增 | `lf_business_retail_consumer` | CoverageSynthesizer | 零售消费与假日购物线索，瞄准Business零售簇。 |
