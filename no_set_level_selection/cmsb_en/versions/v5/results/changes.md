# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准性别偏好排斥、类比/角色刻板、标签免责与正面引言/反虐待；3性2非；PrecisionSurgeon: 收紧免责声明转折LF：仅保留群体性贬损触发，过滤单指个体及角色性别转换表述。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sexist_disclaimer` | PrecisionSurgeon | 排除指示词单指个体及“he/she is a woman”角色表述，保留群体贬损。 |
| 新增 | `lf_sexist_analogy_role` | CoverageSynthesizer | 女性类比笑话、优于男性对比与性别角色义务模式 |
| 新增 | `lf_sexist_hashtag_disclaimer` | CoverageSynthesizer | 标签免责#notsexist/#justsaying等搭配性别词判别性1 |
| 新增 | `lf_sexist_preference_rejection` | CoverageSynthesizer | 以“因性别而厌恶/不吸引/不会”模式覆盖性1残差簇 |
| 新增 | `lf_nonsexist_quote_aphorism` | CoverageSynthesizer | 引用/格言体且含正向道德词、无贬损线索判非性1 |
