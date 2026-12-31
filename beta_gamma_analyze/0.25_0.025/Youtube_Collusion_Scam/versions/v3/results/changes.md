# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 覆盖0类(行情分析/频道闲聊/无推广多轮对话)与1类(改变人生宣传/代客交易背书)残差子簇；PrecisionSurgeon: 收紧市场讨论类LF的0分守卫，补求助/推广/见证/警告语义，删除低精度项。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_no_collusion_channel_banter_lex` | CoverageSynthesizer | 频道吐槽/玩梗词汇且无任何推广词→0 |
| 新增 | `lf_collusion_proxy_trader_endorsement` | CoverageSynthesizer | 代客操盘/操盘手岗位+多赞美见证→1 |
| 新增 | `lf_no_collusion_analytical_market_net` | CoverageSynthesizer | 分析性行情词汇+讨论语气且无推广词→0 |
| 新增 | `lf_collusion_life_change_pitch_lex` | CoverageSynthesizer | 错过机会/改变人生类宣传语净占优→1 |
| 新增 | `lf_no_collusion_conversational_multi_speaker` | CoverageSynthesizer | 多发言者互问行情、全程无引流/见证话术→0 |
