# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增5条非垃圾互补规则，删除零精度频道推广规则。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | JointAgent | 验证集零精度且删后涨分，覆盖价值低，直接删除。 |
| 新增 | `lf_third_person_declaration` | JointAgent | 覆盖第三人称/群体陈述式对话，补足长尾正常评论。 |
| 新增 | `lf_critical_reaction` | JointAgent | 覆盖反问/批评式讨论，不把吐槽误判为垃圾。 |
| 新增 | `lf_at_mention_banter` | JointAgent | 覆盖@回复中的短促玩笑互动，排除推广话术。 |
