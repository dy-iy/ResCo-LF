# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增3条sexist规则与2条non-sexist规则；精修#MKR调侃规则排除侮辱与物化。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_nonsexist_tv_banter` | JointAgent | 保留#MKR调侃价值，新增侮辱/物化/敌意守卫减少误判。 |
| 新增 | `lf_nonsexist_gender_question` | MicroRepair | 新增性别歧视元词、暴力、RT引用、家务贬损及嘲讽问句守卫，收紧中性问句判定。 |
| 新增 | `lf_sexist_kitchen_role` | JointAgent | 瞄准厨房/家庭角色定型与贬低女性职业选择。 |
| 新增 | `lf_sexist_group_negative_general` | JointAgent | 覆盖对男女群体作负面概括的性别歧视表达。 |
| 新增 | `lf_nonsexist_affirm_woman_ability` | JointAgent | 肯定女性能力/选择且排除贬低词，覆盖non-sexist残差。 |
