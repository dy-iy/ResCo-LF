# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 聚焦非垃圾闲聊占比低：用口语标记、短问句、设备评价三路补召回；另补搜索引流与混淆链接垃圾。；PrecisionSurgeon: 删除低精度频道推广LF；保留评价反馈LF但加推广语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_obfuscated_link_spam` | CoverageSynthesizer | 混淆域名/点击链接/晒单话术，抓链接垃圾 |
| 新增 | `lf_short_question_dialogue` | CoverageSynthesizer | 短问句对话且无推广/链接，覆盖提问闲聊 |
| 新增 | `lf_search_solicitation_spam` | CoverageSynthesizer | 搜索指令+奖励/收益词，抓隐蔽引流 |
| 新增 | `lf_casual_conversation_markers` | CoverageSynthesizer | casual markers+无推广词，覆盖闲聊类非垃圾 |
| 新增 | `lf_casual_critique_lexicon` | CoverageSynthesizer | 车辆/设备负面或正面评价，排除推广链接 |
