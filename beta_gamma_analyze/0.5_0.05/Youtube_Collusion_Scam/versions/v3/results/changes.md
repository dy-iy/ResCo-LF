# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 优先补 class0（ada/cardano 行情讨论、clickbait 吐槽、周期持仓闲聊），并用多发言者诱导语料库矩阵覆盖 class1 的 forex/导师引流残差。；PrecisionSurgeon: 收紧市场闲聊LF守卫，删除低覆盖风险LF，扩展加密闲聊LF的通用引流检测

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_crypto_market_banter` | PrecisionSurgeon | 用通用引流/获利见证/渠道模式减少漏报 |
| 新增 | `lf_peer_disagreement_market_thread` | CoverageSynthesizer | 多发言者纯行情争论+高频含混/口语词、零引流词→0 |
| 新增 | `lf_lure_phrase_multi_speaker` | CoverageSynthesizer | 多发言者协作鼓吹外汇/加密高收益、无警告者计数→1 |
| 新增 | `lf_clickbait_channel_critique` | CoverageSynthesizer | 多发言者吐槽标题党/退订频道且贴加密行情话题→0 |
| 新增 | `lf_holder_cycle_banter` | CoverageSynthesizer | ADA/ETH 持仓周期讨论+含混语气、无推广词→0 |
