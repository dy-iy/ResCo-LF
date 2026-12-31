# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准垃圾引流（域名变形、订阅号召、社交链接）与正常短评/长评；用结构正则与短文本/反思语篇规则。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_name_praise_ham` | CoverageSynthesizer | 超短纯名称/赞美评论，排除推广词与链接。 |
| 新增 | `lf_spaced_domain_promo_spam` | CoverageSynthesizer | 检测空格/实体混淆域名并配引流动词，覆盖引流垃圾。 |
| 新增 | `lf_subscribe_imperative_spam` | CoverageSynthesizer | 覆盖请订阅、点赞订阅及观看引导，补轻量订阅乞求。 |
| 新增 | `lf_reflective_contrast_ham` | CoverageSynthesizer | 长评含歌曲/音乐词与至少两个转折评价信号。 |
