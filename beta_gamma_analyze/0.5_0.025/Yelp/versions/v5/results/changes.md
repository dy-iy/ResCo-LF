# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负类残差：失望转折、服务摩擦、订单错漏；兼顾正类混合净极性，以词表平衡为主；PrecisionSurgeon: 收紧正面对比/正面服务LF的否定与收尾守卫，修复负面否定句的误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_service` | PrecisionSurgeon | 加负面收尾否决，防局部好评误判整体正面 |
| 修改 | `lf_pos_contrast_lexicon` | PrecisionSurgeon | 加否定感知计数与负面收尾否决，去掉裸recommend |
| 新增 | `lf_neg_order_food_fail` | CoverageSynthesizer | 负类订单错漏与食物质量投诉：错误订单/等待/冷焦同现 |
| 新增 | `lf_neg_service_escalation` | CoverageSynthesizer | 负类服务升级簇：强负面服务词与管理/流程上下文共现 |
| 新增 | `lf_pos_recommend_return` | CoverageSynthesizer | 正类推荐/回头承诺短语，排除否定与不回头语境 |
