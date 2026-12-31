# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对negative类残差簇0/1/2，以lexicon_balance为主，新增失望、房间、服务、性价比净极性及有证据的不推荐规则，降低误报。；PrecisionSurgeon: 删除两个低收益高冲突短句LF，重写净词典LF：词边界、否定守卫与语境排除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_helpful_staff` | PrecisionSurgeon | 删后涨分，跨句/环境友好等正面片段误伤，难简单边界修复 |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 改用词边界与否定窗口，排除unfriendly、not recommend等误计 |
| 新增 | `lf_neg_lex_value_net` | CoverageSynthesizer | 瞄准簇0/2不值、浪费钱、性价比低与误导性定价，强短语加权净负。 |
| 新增 | `lf_neg_lex_room_condition_net` | CoverageSynthesizer | 瞄准簇1房间狭小、陈旧、脏污、噪音等条件抱怨，尾部加权净负判定。 |
| 新增 | `lf_neg_lex_service_attitude_net` | CoverageSynthesizer | 瞄准簇1/2服务态度差、无帮助、低效等抱怨，净负且线索充分才判负。 |
