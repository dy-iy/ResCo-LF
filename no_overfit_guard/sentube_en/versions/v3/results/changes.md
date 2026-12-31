# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 聚焦non-spam汽车讨论、情感净评与笑声闲聊三大残差；辅以赠机自述、搜索引流两类spam。；PrecisionSurgeon: 收紧频道推广与评测反馈边界，加垃圾链接/语境守卫并提交删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_vehicle_opinion_thread` | CoverageSynthesizer | 汽车话题词+观点词+人称，覆盖类0大型残差 |
| 新增 | `lf_search_money_scheme` | CoverageSynthesizer | 搜索指引+赚钱/免费设备话术，覆盖类1引流 |
| 新增 | `lf_free_device_testimonial` | CoverageSynthesizer | 自述免费获得设备并指向站点，覆盖类1赠机 |
| 新增 | `lf_first_person_product_balance` | CoverageSynthesizer | 净极性评分+第一人称产品评价，覆盖类0长评 |
| 新增 | `lf_laughter_conversational` | CoverageSynthesizer | 笑声口语标记+无推广线索，覆盖类0闲聊 |
