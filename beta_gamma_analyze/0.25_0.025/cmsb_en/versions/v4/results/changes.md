# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 残差聚焦sexist否定偏好/群体贬低/男性偏好与角色规训及non-sexist反歧视呼吁/身高提问；PrecisionSurgeon: 收紧两个问题LF：hashtag LF改为仅显式正向信号才判0，避免默认0误伤；disclaimer LF排除特指单人与身份陈述并加入强制群体+刻板谓语要求。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sexist_not_attracted_female` | CoverageSynthesizer | 瞄准sexist残差簇0：第一人称否定女性吸引力或能力，含女性词即判1 |
| 新增 | `lf_nonsexist_height_girl_question` | CoverageSynthesizer | 瞄准non-sexist残差簇0：身高/性别事实提问，无贬损即判0 |
| 新增 | `lf_nonsexist_callout_sexism` | CoverageSynthesizer | 瞄准non-sexist残差簇0：第三人称反歧视呼吁，排除自我免责 |
| 新增 | `lf_sexist_group_inferiority_explicit` | CoverageSynthesizer | 瞄准sexist残差簇2：群体贬低断言、男性优越比较与能力否定 |
