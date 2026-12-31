# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增四条性别歧视泛化规则与一条非歧视“像男人”规则，并精修三条问题LF边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sexist_disclaimer` | JointAgent | 排除个体泄愤和影视角色换性别语境，加入女权贬损模式。 |
| 修改 | `lf_nonsexist_url_context` | JointAgent | 归一化撇号并补充角色分工、排斥及反SJW语境守卫。 |
| 修改 | `lf_nonsexist_women_positive` | JointAgent | 排除物化、反女权标签与否定语境，保留正向女性表达。 |
| 新增 | `lf_sexist_gender_generalization` | JointAgent | 覆盖性别群体负面泛化与能力贬低，提升sexist召回。 |
| 新增 | `lf_nonsexist_like_a_man` | JointAgent | 覆盖中性“像男人”比较表达，避开性别辱骂与规训。 |
