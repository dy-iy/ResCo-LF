# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增3条负面和2条正面长文本净极性/设施/服务规则，并外科收紧3条误伤LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | JointAgent | 加入整体强负面守卫，避免局部夸员工误判整体好评。 |
| 新增 | `lf_positive_tail_balance` | JointAgent | 长点评后半段正面总结加权，覆盖整体好评。 |
| 新增 | `lf_negative_net_sentiment` | JointAgent | 针对负面长文本，用强负面词净数突破低召回。 |
| 新增 | `lf_negative_service_value` | JointAgent | 补充服务态度、价格欺诈和虚假宣传类负面。 |
| 新增 | `lf_negative_facility_issue` | JointAgent | 覆盖客房/设施故障与脏乱差的具体负面语义。 |
