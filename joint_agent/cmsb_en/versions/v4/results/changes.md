# v3 → v4

本轮决策：新增 LF。JointAgent: 新增3条性别贬损模式与2条非性别歧视守卫，并收紧#MKR调侃规则避免漏判。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sexist_aversion_women_group` | JointAgent | 捕捉“讨厌女性做某事”及“对女性群体无兴趣”的排斥 |
| 新增 | `lf_sexist_dismiss_women_interests` | JointAgent | 覆盖“不觉得女性有趣/聪明”的贬低性偏好表述 |
| 新增 | `lf_nonsexist_sexism_callout` | JointAgent | 将公开指责性别歧视的表述判为非性别歧视 |
