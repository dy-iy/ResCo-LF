# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准non-spam残差簇：车评对比、短设备聊、评价净极性、长推理、正面热情，共5条互补新LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_reasoning_comment_long` | CoverageSynthesizer | 长文本含推理或观点线索且无推广结构，判非垃圾 |
| 新增 | `lf_positive_enthusiasm_no_spam` | CoverageSynthesizer | 正面热情评价且无赠品链接激励，判非垃圾 |
| 新增 | `lf_vehicle_comparative_context` | CoverageSynthesizer | 车辆语境加比较或拥有表述判非垃圾，排除赠品链接 |
