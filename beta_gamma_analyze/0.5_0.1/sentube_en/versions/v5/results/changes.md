# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补0类：拥有陈述/产品短句/识别问句/配音吐槽；1类：价格推销。；PrecisionSurgeon: lf_channel_promotion 精度为0且删除有正收益，建议删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | 两条验证错例均误伤非垃圾评论，覆盖极低且删除涨分，直接移除。 |
| 新增 | `lf_price_purchase_spam` | CoverageSynthesizer | 1类：价格数字与购买/网站/折扣促销语共现 |
| 新增 | `lf_video_production_critique` | CoverageSynthesizer | 0类：吐槽音效/剪辑/摄像制作质量，非广告语境 |
| 新增 | `lf_media_identification_query` | CoverageSynthesizer | 0类：询问视频中车型/歌曲名称并带时间戳或this/that |
