# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 本轮主攻0类召回：用三条语篇词典净分和两条跨发言结构规则覆盖行情闲聊、持仓恐慌、宏观辩论与无引流讨论。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_peer_allocation_banter_zero` | CoverageSynthesizer | 覆盖多发言者币种配置、价格与持仓闲聊；无导师、引流或获利见证时判0。 |
| 新增 | `lf_coordinated_dm_testimonial_one` | CoverageSynthesizer | 覆盖私联渠道、投资指导与多人获利见证的组合型协同引流；带符号号码亦识别。 |
| 新增 | `lf_holding_panic_dca_zero` | CoverageSynthesizer | 识别持仓、恐慌、补仓与鼓励式散户互聊，缺少引流或盈利见证时判0。 |
