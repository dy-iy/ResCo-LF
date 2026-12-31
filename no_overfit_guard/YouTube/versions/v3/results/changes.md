# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补齐短评点赞类ham与链接/订阅/求赞类spam残差

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_critical_reflective_ham` | CoverageSynthesizer | 带反思/评价/个人观点的非推广评论归ham |
| 新增 | `lf_imperative_subscribe` | CoverageSynthesizer | 显式祈使订阅请求，覆盖非自频道式订阅垃圾 |
| 新增 | `lf_solo_positive_ham` | CoverageSynthesizer | 极短纯正面反应词归ham，避开推广词与特有人名 |
| 新增 | `lf_link_engagement_bait` | CoverageSynthesizer | 链接加求赞/评论/订阅/投票互动，覆盖链接型引流 |
| 新增 | `lf_like_request_bait` | CoverageSynthesizer | 明确求赞/点赞我的内容，排除个人喜欢表达 |
