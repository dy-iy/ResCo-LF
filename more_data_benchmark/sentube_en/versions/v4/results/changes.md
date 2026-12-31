# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 五条非垃圾候选：短产品问句、it比较陈述、欲望短评、选择对比问句与多信号闲谈，覆盖残差子簇。；PrecisionSurgeon: 删除零精度频道推广LF；收紧搜索诱饵，去除仅购机或可用性误触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_search_bait_spam` | PrecisionSurgeon | 收紧claim，去除仅购机或'it works'触发，保留导流组合。 |
| 新增 | `lf_casual_signal_multiple` | CoverageSynthesizer | 利用泛化闲聊信号卡：just/like/it's/know等至少两枚且无引流价格，覆盖长尾非垃圾。 |
| 新增 | `lf_desire_short_comment` | CoverageSynthesizer | 瞄准非垃圾欲望短评：want/love/buy an+设备等表达，且无链接与价格引流。 |
| 新增 | `lf_short_product_question` | CoverageSynthesizer | 瞄准非垃圾疑问子簇：短问句含产品/车辆词且无引流促销，补足提问类召回。 |
| 新增 | `lf_choice_comparison_question` | CoverageSynthesizer | 覆盖产品对比/选择子簇：which/vs/better/best或A or B问句，无引流词。 |
