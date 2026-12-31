# v2 → v4

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增覆盖scam申请跳转与佣金诱骗，补充non-scam语篇规则；收紧3条缺陷LF边界并给出删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_spare_time_income` | JointAgent | 增加结构化岗位与销售招聘排除项并提高收入承诺门槛。 |
| 新增 | `lf_scam_application_redirect_link` | JointAgent | 瞄准scam申请跳转与聚合链接，强模式加弱线索组合提升精准。 |
| 新增 | `lf_nonscam_local_role_template` | JointAgent | 识别本地正规岗位模板，修复行政类误判并补充non-scam覆盖。 |
| 新增 | `lf_scam_apply_instruction_anomaly` | JointAgent | 瞄准scam第三方投递指示异常，覆盖跳转链接类样本。 |
