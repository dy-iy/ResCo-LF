# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 优先补足non-spam召回：新增测试请求、@对话、闲聊脏话、求助问答与反驳纠正规则，避开促销词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_disagreement_correction` | CoverageSynthesizer | 识别对视频或观点的反驳纠正，非广告 |
| 新增 | `lf_tech_help_question` | CoverageSynthesizer | 识别关于设备功能/兼容性的求助问句 |
| 新增 | `lf_conversational_mention_reply` | CoverageSynthesizer | 识别@用户展开的普通对话回复，排除广告词 |
| 新增 | `lf_viewer_test_request` | CoverageSynthesizer | 识别请作者测试/对比设备的长评论，排除促销词 |
