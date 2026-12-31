# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: ham召回落后：补口语计划、短信缩写、温情社交、问候这四类ham，另补媒体下载spam

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_warm_social_ham` | CoverageSynthesizer | ham：温情社交词加人称代词，严格排除促销和链接 |
| 新增 | `lf_textspeak_warm_ham` | CoverageSynthesizer | ham：短信缩写叠加叠字和温情词，排除数字与推广 |
| 新增 | `lf_informal_future_ham` | CoverageSynthesizer | ham：含 gonna/wanna 等口语计划词，且无数字、链接或促销 |
| 新增 | `lf_media_promo_spam` | CoverageSynthesizer | spam：铃声、下载、壁纸等媒体词叠加上回复指令 |
