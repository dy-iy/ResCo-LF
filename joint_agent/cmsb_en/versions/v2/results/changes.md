# v1 → v2

本轮决策：新增 LF。JointAgent: 新增5条规则覆盖女性贬损、角色刻板、正面庆祝、URL与#mkr调侃；精修免责声明排除个体及虚构语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_nonsexist_url_context` | JointAgent | 利用URL强非性别歧视信号，排除明确贬损后投0。 |
| 新增 | `lf_nonsexist_women_positive` | JointAgent | 覆盖妇女节庆祝与正面肯定，并排除刻板贬损。 |
| 新增 | `lf_nonsexist_tv_banter` | JointAgent | #mkr节目语境调侃多为非性别歧视，排除群体贬损。 |
| 新增 | `lf_sexist_group_negative` | JointAgent | 覆盖否定偏好与女性职业/能力贬损，瞄准sexist类。 |
| 新增 | `lf_sexist_role_stereotype` | JointAgent | 识别‘真男人’及家庭分工/约会角色刻板印象。 |
