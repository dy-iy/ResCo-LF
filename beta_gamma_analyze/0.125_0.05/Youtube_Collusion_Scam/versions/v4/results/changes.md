# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准0类残差：闲聊串、行情持仓串、标题吐槽、长串与视频问答，用净词典与跨发言结构。；PrecisionSurgeon: 市场机制LF误伤协同勒索串；收紧并加泛化招揽守卫，同时保留删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_market_mechanics_discussion` | PrecisionSurgeon | delete_delta_q>0，覆盖低且训练冲突，删除更稳 |
| 新增 | `lf_banter_thread_no_promo` | CoverageSynthesizer | 0类短闲聊串：多发言者调侃互动且无任何引荐/获利词 |
| 新增 | `lf_long_chatter_no_pitch` | CoverageSynthesizer | 0类长串残差：4+发言者加密行情闲聊，无引流与求助链条 |
| 新增 | `lf_video_reference_qa_no_promo` | CoverageSynthesizer | 0类视频问答簇：时间戳/下图链接/频道互问，无引流词 |
| 新增 | `lf_position_chat_without_solicitation` | CoverageSynthesizer | 0类行情残差：第一人称持仓/恐慌+DCA讨论，无招揽词 |
