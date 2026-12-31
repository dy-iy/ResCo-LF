# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准正类口碑反转/情感工艺与负类失望拖沓/结构混乱子簇，主用尾段加权净极性。；PrecisionSurgeon: 三LF均有覆盖价值且删除掉分，本轮仅做边界收紧：补否定/让步守卫与语境过滤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_tail_turnaround_net` | CoverageSynthesizer | 正类混合评论：尾段加权净极性需转正，覆盖先抑后扬。 |
| 新增 | `lf_pos_craft_emotion_lex` | CoverageSynthesizer | 正类情感与工艺词汇净分，尾段加权，抓动人/演技/导演赞美。 |
| 新增 | `lf_neg_disappoint_drag_lex` | CoverageSynthesizer | 负类失望拖沓：无聊、慢、没兑现预期等尾段加权净负。 |
| 新增 | `lf_neg_incoherent_mess_lex` | CoverageSynthesizer | 负类结构制作失败：混乱、编剧/演技差、情节漏洞净负。 |
| 新增 | `lf_pos_critics_reversal` | CoverageSynthesizer | 正类口碑反转：批评者辩护、被低估、意外好看等模式。 |
