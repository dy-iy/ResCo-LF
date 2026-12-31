# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 本轮补齐负类召回：强化转折净极性、比较退让与工艺缺陷模式；正类补推荐与情感共鸣；三条问题LF做边界守卫与降噪。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_audience_appeal` | JointAgent | 删除：精度仅0.68且删除净收益为正 |
| 新增 | `lf_negative_craft_flaws` | JointAgent | 负类：缺乏实质、未达预期、工艺缺陷模式 |
| 新增 | `lf_negative_concessive_verdict` | JointAgent | 负类净极性：转折末段3倍加权，否定短语计负 |
| 新增 | `lf_positive_emotional_resonance` | JointAgent | 正类：情感共鸣净分+末段加权，拒否定 |
| 新增 | `lf_positive_endorsement_phrases` | JointAgent | 正类：推荐短语+双赞美词，拒否定比较 |
