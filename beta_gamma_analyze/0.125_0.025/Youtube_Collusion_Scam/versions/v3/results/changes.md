# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮聚焦class0低召回残差（闲聊/恶搞/频道吐槽/链接标记）与class1通用交易吹捧链，采用词典净分与跨发言结构范式。；PrecisionSurgeon: 收紧市场/风险讨论守卫，扩展加密闲聊的引流与见证排除

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_market_mechanics_discussion` | PrecisionSurgeon | delete_delta_q>0且覆盖低，删除可小幅涨分 |
| 修改 | `lf_crypto_market_banter` | PrecisionSurgeon | 扩展引流、人格背书和收益见证排除，保住覆盖 |
| 新增 | `lf_discussion_banter_lexicon` | CoverageSynthesizer | 瞄准class0：长串中纯行情/观点闲聊占主导且无引流话术，尾段加权 |
| 新增 | `lf_generic_trading_hype_chorus` | CoverageSynthesizer | 瞄准class1：多名不同发言者围绕交易/投资泛化吹捧且互不质疑 |
| 新增 | `lf_help_seeking_platform_advice_chain` | CoverageSynthesizer | 瞄准class1：求助如何找专业操盘者，另有发言给平台/建议式引流 |
