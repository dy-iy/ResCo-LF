# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 覆盖非性别歧视的个人辱骂、女性致敬、链接新闻子簇，及性别歧视的群体贬损与第一人称厌恶；PrecisionSurgeon: 收紧否认式转折守卫：排除特指个体与性别转换表述，保留群体泛化。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_nonsexist_link_gender_topic` | CoverageSynthesizer | 含链接的女性/性别话题分享，无贬损与第一人称抱怨 |
| 新增 | `lf_sexist_group_negative` | CoverageSynthesizer | 女性群体词与贬损谓词共现的泛化断言，判1 |
| 新增 | `lf_nonsexist_women_appreciation` | CoverageSynthesizer | 女性致敬/美丽有力/爱女性子簇，无贬损线索归0 |
| 新增 | `lf_sexist_disdain_pattern` | CoverageSynthesizer | 第一人称厌恶女性群体与父权保护式断言，判1 |
| 新增 | `lf_nonsexist_individual_insult` | CoverageSynthesizer | 针对个人的辱骂但无群体泛化词，判0 |
