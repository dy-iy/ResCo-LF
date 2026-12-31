# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 聚焦 non-spam 设备比较、兼容提问、使用评估与车辆中性语境，补搜索引流垃圾。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_search_funnel_testimonial_spam` | CoverageSynthesizer | 无链接的搜索引流与见证式推广。 |
| 新增 | `lf_vehicle_neutral_context_non_spam` | CoverageSynthesizer | 车辆话题的中性观察或提及，不依赖品牌词。 |
| 新增 | `lf_device_question_compatibility_non_spam` | CoverageSynthesizer | 设备兼容、版本与拥有条件类疑问。 |
| 新增 | `lf_device_comparison_non_spam` | CoverageSynthesizer | 覆盖设备比较与转折语境，排除推广词。 |
| 新增 | `lf_tech_usage_evaluation_non_spam` | CoverageSynthesizer | 设备功能使用评估（可或不可、打字、屏幕等）。 |
