# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 3条class0(技术问答/闲聊嘲讽/价格玩笑)+2条class1(感恩见证、引荐指令)，以lexicon_balance+结构规则互补。；PrecisionSurgeon: 删除低质风险LF；收紧行情与同伴对话LF，加求助、金额和引流守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_peer_dialogue_no_promo_structural` | PrecisionSurgeon | 加求助、金额、合约地址、见证词等守卫 |
| 新增 | `lf_referral_instruction_structural` | CoverageSynthesizer | 出现引荐指令/报我名字/搜导师名等协调语句且无质疑,判1。 |
| 新增 | `lf_casual_banter_lexicon` | CoverageSynthesizer | 多发言轻松调侃(lol/bro/表情)且无导师、联系方式、收益词,判0。 |
