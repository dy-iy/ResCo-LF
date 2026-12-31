# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 非垃圾残差长讨论/情感评测/纠错三类，加网址购买与短链引流两广告类；PrecisionSurgeon: 收紧频道引流触发条件，排除转述/防御语境，需强索求信号；同时保留删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_shortlink_bait` | CoverageSynthesizer | 短链域名或带促销语网址→广告，覆盖短链残差 |
| 新增 | `lf_website_purchase_solicit` | CoverageSynthesizer | 谷歌搜索、网站、在线购买等引流句式→广告 |
| 新增 | `lf_no_promo_topic_talk` | CoverageSynthesizer | 长话题讨论+转折词且无引流信号→非垃圾，覆盖最大残差簇 |
| 新增 | `lf_disagreement_correction` | CoverageSynthesizer | 纠错/反驳/否定话语→非垃圾，覆盖短对话簇 |
| 新增 | `lf_evaluative_contrast_balance` | CoverageSynthesizer | 净情感评分+转折/尾段加权，宽松长评测→非垃圾 |
