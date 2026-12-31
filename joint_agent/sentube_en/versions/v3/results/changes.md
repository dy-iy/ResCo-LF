# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增3条非垃圾与2条垃圾互补规则；收紧频道推广并修补casual守卫；删除无效频道推广。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_casual_opinion` | JointAgent | 加域名/免费/金钱守卫并收紧第一人称条件 |
| 新增 | `lf_free_device_domain_bait` | JointAgent | 免费设备+域名/站点/调查引流，跨样本泛化 |
| 新增 | `lf_conversational_question` | JointAgent | 短问句含产品视频词，无推广则判非垃圾 |
| 新增 | `lf_interjection_banter` | JointAgent | 覆盖短感叹/玩笑+车型科技词，排除推广与链接 |
| 新增 | `lf_product_comparison_opinion` | JointAgent | 比较级产品评价且无促销语境，扩召回非垃圾 |
