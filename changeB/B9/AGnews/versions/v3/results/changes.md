# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦Business与Sports残差子簇：财务指标、并购监管、高管交易、比分纪实、消费电子硬件五类互补规则。；PrecisionSurgeon: 三LF均保留并收紧边界：公司行动降误伤、计算与科学加语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_technology_science` | PrecisionSurgeon | 卫星商业/电信语境加守卫，仅保留航天科学语义 |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 改用词边界并加军事/政治takeover守卫，提高强项阈值 |
| 新增 | `lf_sports_scoreline_hint` | CoverageSynthesizer | Sports残差：得分/胜利/赛季词叠加赛事语境，排除游戏硬件。 |
| 新增 | `lf_scitech_gadget_hardware` | CoverageSynthesizer | Sci/Tech残差：消费电子/硬件/网络设备词多命中，排除体育。 |
| 新增 | `lf_biz_market_metrics` | CoverageSynthesizer | Business残差：强财务词与软市场词共同命中，排除体育语境。 |
| 新增 | `lf_biz_trade_merger_lex` | CoverageSynthesizer | Business：贸易制裁/并购/监管短语需叠加商业上下文。 |
| 新增 | `lf_biz_deal_announcement` | CoverageSynthesizer | Business：收购/股权/出售+金额或公司主体模式，排除体育。 |
