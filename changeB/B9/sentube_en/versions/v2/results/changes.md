# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮补非垃圾口语观点/提问/吐槽，并以赠品码与短链漏斗覆盖垃圾；PrecisionSurgeon: 收紧特征提问的语境与垃圾链接守卫，评价类 LF 排除赠品推广语境，删除误报严重的频道推广 LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | 两条有效投票都判错，删除带来的正收益接近零，因此整体删除它 |
| 修改 | `lf_review_feedback` | PrecisionSurgeon | 命中赠品、Google 搜索或链接推广时弃权，避免被垃圾评论触发 |
| 修改 | `lf_feature_question` | PrecisionSurgeon | 先去除 URL 和推广词，并要求出现疑问词，避免 URL 中问号误报 |
| 新增 | `lf_giveaway_funnel_structure` | CoverageSynthesizer | 覆盖短链免费赠品与分步下载换奖励漏斗垃圾 |
| 新增 | `lf_bonus_code_giveaway` | CoverageSynthesizer | 覆盖赠品码/返利码与下载应用换奖励的垃圾 |
| 新增 | `lf_critical_reaction` | CoverageSynthesizer | 覆盖非垃圾吐槽与批评反应，排除推广词 |
| 新增 | `lf_personal_opinion_stance` | CoverageSynthesizer | 覆盖非垃圾个人观点长评论，排除推广线索 |
| 新增 | `lf_conversational_question` | CoverageSynthesizer | 覆盖非垃圾口语提问，排除赠品/链接/金钱线索 |
