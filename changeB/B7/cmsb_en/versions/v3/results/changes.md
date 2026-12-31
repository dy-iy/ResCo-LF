# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 3条攻击性歧视残差（家庭角色、能力贬低、第一人称轻视），2条补非性歧视（真人秀话题、中性性别格言引用）。；PrecisionSurgeon: 收紧否认式性别歧视的个体指责误伤，并补全带链接性别歧视内容的排除模式。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sexist_disclaimer` | PrecisionSurgeon | 排除转折后针对个体女性或性别转换的个例，保留群体刻板评论。 |
| 修改 | `lf_new_nonsexist_link_women_topic` | PrecisionSurgeon | 统一撇号并补入“不应/不属于/不适合女性”等链接歧视触发。 |
| 新增 | `lf_new_nonsexist_show_hashtag` | CoverageSynthesizer | 瞄准非性歧视残差簇1和train未覆盖簇1：真人秀话题标签（mkr/kat） |
| 新增 | `lf_new_sexist_women_dismissal` | CoverageSynthesizer | 瞄准性歧视簇0：第一人称轻视女性+泛化语境（nowadays/expected/majority） |
| 新增 | `lf_new_sexist_women_inferiority` | CoverageSynthesizer | 瞄准性歧视残差簇0/2：女性能力贬低、情绪化刻板、体育排斥 |
| 新增 | `lf_new_nonsexist_gender_maxim` | CoverageSynthesizer | 瞄准非性歧视残差簇0：中性/正面性别格言、引用与like a man表达 |
| 新增 | `lf_new_sexist_gender_role` | CoverageSynthesizer | 瞄准性歧视残差簇1：家庭角色强制（stay home wife、厨房/服侍、妻子应留家） |
