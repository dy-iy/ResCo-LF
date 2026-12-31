# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 3条补non-spam(极性平衡/讨论提问/口语吐槽)，2条补spam(混淆链接/中奖自述)；PrecisionSurgeon: 收紧问题LF并删除低精度LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_feature_question` | PrecisionSurgeon | 加入广告/链接/免费等促销词排除，避免误报 |
| 新增 | `lf_obfuscated_link_lure` | CoverageSynthesizer | 混淆域名/短链含引流语境，精准捕spam |
| 新增 | `lf_informal_banter_reaction` | CoverageSynthesizer | 口语吐槽/感叹与直接称呼，覆盖闲聊簇 |
