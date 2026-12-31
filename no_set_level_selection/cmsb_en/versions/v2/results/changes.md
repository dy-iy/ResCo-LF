# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补足非性别歧视（新闻链接、节日庆祝、赞美女性的语境）与性别歧视（厌女评论、泛化贬低）两类残差覆盖，同时覆盖这两类。；PrecisionSurgeon: 收紧否认式转折规则，仅匹配针对女性群体的刻板评论，避免个体提及误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_nonsexist_url_report` | CoverageSynthesizer | 包含链接的性别中性新闻或纪念文本，没有辱骂词，判为非歧视 |
| 新增 | `lf_sexist_dislike_female_role` | CoverageSynthesizer | 第一人称排斥女性担任体育解说或主持等具体角色，判为歧视 |
| 新增 | `lf_nonsexist_womensday_tag` | CoverageSynthesizer | 妇女节或女性权利话题标签且无贬损词，判为非歧视 |
| 新增 | `lf_nonsexist_woman_appreciation` | CoverageSynthesizer | 明确赞美女性品质或肯定女性贡献的表达，判为非歧视 |
| 新增 | `lf_sexist_generalized_inability` | CoverageSynthesizer | 归因整个性别群体能力不足、情绪化或不能胜任领导，判为歧视 |
