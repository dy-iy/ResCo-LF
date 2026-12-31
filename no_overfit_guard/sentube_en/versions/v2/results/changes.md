# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖non-spam闲聊、短问句、吐槽与spam礼品码、短链引流，词典平衡与结构混合。；PrecisionSurgeon: 收紧特征询问为纯问句且无推广，频道推广需强推广线索，评测LF加引流守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_feature_question` | PrecisionSurgeon | 改为问句结构并排除推广/链接线索，降低误报 |
| 新增 | `lf_reward_code_scam` | CoverageSynthesizer | 奖励卡或积分加兑换码机制组合，跨词面识别推广。 |
| 新增 | `lf_shortlink_referral` | CoverageSynthesizer | 短链域名加引导词，识别站外引流垃圾评论。 |
| 新增 | `lf_short_product_question` | CoverageSynthesizer | 短文本产品问句或第一人称观点，覆盖车型与设备问答残差。 |
| 新增 | `lf_banter_insult_short` | CoverageSynthesizer | 短文本吐槽辱骂玩笑且无推广词，判non-spam。 |
