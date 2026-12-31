# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补 class0 长串闲聊/批评无引流（净极性加权），并补 class1 见证+私联暗号结构；PrecisionSurgeon: 两 LF 删除均降分，保留；扩宽推广与见证守卫边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_crypto_market_banter` | PrecisionSurgeon | 扩宽推广、联络、导师姓名与利润见证守卫，减少误判 0 |
| 修改 | `lf_new_debate_no_promo` | PrecisionSurgeon | 补充联络、导师见证、求助及 scam 守卫，避免误判 0 |
| 新增 | `lf_one_lex_testimonial_ledger` | CoverageSynthesizer | 多发言者叠加获利见证+导师/专家词，无警告时判1 |
| 新增 | `lf_zero_lex_chat_no_pitch` | CoverageSynthesizer | 长串纯行情调侃无任何引流/导师联系线索，后段加权净分判0 |
| 新增 | `lf_one_struct_dm_channel_handle` | CoverageSynthesizer | 含引流私联暗号（模糊通讯渠道/编号化账号）+投资指南话术判1 |
