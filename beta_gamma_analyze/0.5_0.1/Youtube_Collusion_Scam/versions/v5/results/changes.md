# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: class0残差(离题闲聊/价格预测争论/批评质疑)3条；class1(FOMO催单/平台服务推荐)2条，词典净分与结构门控。；PrecisionSurgeon: 删除低精度风险讨论LF；收紧加密辩论LF，遇求助/获利/导师信号即弃权。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_crypto_debate_net_zero` | PrecisionSurgeon | 补充求助、获利见证和导师代交易等信号，命中时弃权，避免误判为0。 |
| 新增 | `lf_fomo_crypto_opportunity_one` | CoverageSynthesizer | 催单FOMO话术叠加加密投资金额或多投资词共现，判1 |
| 新增 | `lf_offtopic_banter_no_promo_zero` | CoverageSynthesizer | 多发言离题社会或科学争论且无任何引流或背书，判0 |
| 新增 | `lf_platform_service_advice_chain_one` | CoverageSynthesizer | 求助投资平台后多人以服务推荐和使用见证呼应，判1 |
| 新增 | `lf_critique_thread_no_promo_zero` | CoverageSynthesizer | 多发言批评质疑或争论预测者，无导师推荐与联络方式，判0 |
