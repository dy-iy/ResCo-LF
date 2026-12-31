# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类长文收尾净贬、个人厌恶与演技/剧情批评，并以辩护/惊喜覆盖正类残差。；PrecisionSurgeon: 收紧尾部、推荐、强赞美三个LF的边界，补充否定前缀与周边负面语境否决；另附两个删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | PrecisionSurgeon | 删除后能涨分，条件句与“nothing worth seeing”等误报难净修 |
| 新增 | `lf_neg_aspect_critique_balance` | CoverageSynthesizer | 负类演技/剧情/导演近邻批评词，补具体方面残差 |
| 新增 | `lf_neg_personal_dislike_verdict` | CoverageSynthesizer | 负类第一人称厌恶、失望、离场等总评句式 |
| 新增 | `lf_neg_tail_balance_v2` | CoverageSynthesizer | 负类长文尾部净贬词加权，补收尾低置信残差 |
| 新增 | `lf_pos_positive_surprise` | CoverageSynthesizer | 正类低预期/超预期惊喜短语，覆盖意外好评残差 |
