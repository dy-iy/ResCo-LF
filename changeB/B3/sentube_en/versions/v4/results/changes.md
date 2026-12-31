# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮主攻 non-spam 的长评观点、购买欲、好奇提问、闲聊与亲历分享五类残差子簇。；PrecisionSurgeon: 收紧频道推广请求语境；评测反馈遇推广信号弃权

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_review_feedback` | PrecisionSurgeon | 遇链接/免费赠品/诱导搜索时弃权，避免误判0 |
| 新增 | `lf_informal_banter_laugh` | CoverageSynthesizer | 笑声玩笑等非正式闲聊，排除促销内容 |
| 新增 | `lf_opinion_sentiment_net` | CoverageSynthesizer | 正负词净分投非垃圾，排除促销链接赠品 |
