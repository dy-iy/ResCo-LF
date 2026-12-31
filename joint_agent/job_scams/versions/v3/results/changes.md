# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增3条诈骗语义规则与2条非诈骗结构规则，并对外科修复3条问题LF及删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_spare_time_income` | JointAgent | 排除普通佣金销售与经理岗位，须同时有低门槛和快速现金 |
| 新增 | `lf_nonscam_operational_task_detail` | JointAgent | 具体运营任务描述且无诈骗话术，判正常 |
