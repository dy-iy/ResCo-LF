# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准non-spam残留：时间戳导航、车型赞美、设备对比、车辆动作疑问；补零售标价诈骗。；PrecisionSurgeon: lf_channel_promotion 精度为0且删除收益为正，直接删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | 验证投票全错、精度为0且delete_delta_q>0，边界难泛化修复。 |
| 新增 | `lf_vehicle_action_query_non_spam` | CoverageSynthesizer | 询问或描述车辆动作细节，无任何推广词。 |
| 新增 | `lf_timestamp_nav_non_spam` | CoverageSynthesizer | 含时间戳且无推广词，多为视频定位或普通讨论。 |
| 新增 | `lf_device_compare_non_spam` | CoverageSynthesizer | 设备参数词加比较词，排除促销、搜索与域名词。 |
| 新增 | `lf_auto_praise_non_spam` | CoverageSynthesizer | 车型词加赞美或感叹，且排除价格、链接和促销词。 |
