# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 补齐sexist的男性规训、群体贬损、否认式偏见及non-sexist身高/mkr闲聊。；PrecisionSurgeon: 收紧lf_sexist_disclaimer：排除个体指称与角色性别互换，仅保留群体泛化转折

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_new_nonsexist_height_question` | CoverageSynthesizer | 身高疑问句无贬损，覆盖class0大子簇。 |
| 新增 | `lf_new_sexist_disclaimer_gender` | CoverageSynthesizer | 否认性别歧视+性别/贬损线索，扩召回。 |
