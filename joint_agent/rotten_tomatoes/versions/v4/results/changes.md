# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增5条互补规则覆盖负类连接缺失/结构松散/保守，正类人文洞察/题材评价；精修三条问题规则并删除低价值短语规则。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_worth_seeing` | JointAgent | 排除先扬后抑与“几乎值得看”反讽，保留核心推荐 |
| 新增 | `lf_positive_humane_insight` | JointAgent | 正类人文洞察/温情幽默，末段加权抑制先贬后扬 |
| 新增 | `lf_negative_safe_or_superficial` | JointAgent | 覆盖负类“安全保守/说教自满/浅薄”子簇 |
| 新增 | `lf_negative_episodic_or_unfocused` | JointAgent | 覆盖负类“片段化/无主线”子簇，强调结构失焦 |
| 新增 | `lf_negative_lacks_connection` | JointAgent | 覆盖负类“无法共情/情感冷漠”子簇，跨影片泛化 |
