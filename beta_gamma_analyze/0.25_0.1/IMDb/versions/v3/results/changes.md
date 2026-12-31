# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补足负面混合失望与劝退簇，正面工艺与辩护簇；3负2正，尾部加权净极性。；PrecisionSurgeon: 收紧推荐/判定短语的否定与反转守卫，尾部净情感需为正

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | PrecisionSurgeon | delete_delta_q>0且短语误伤偏高，直接删除 |
| 新增 | `lf_neg_confusion_cheated_balance` | CoverageSynthesizer | 负面簇1：困惑、无意义、被骗感与负面质量词尾部加权。 |
| 新增 | `lf_pos_underrated_defense` | CoverageSynthesizer | 正面簇2：被低估/忽视、为差评辩护，偏尾部积极词。 |
| 新增 | `lf_neg_warning_advice` | CoverageSynthesizer | 负面劝退/止损模式：别浪费时间、避开、不值得看。 |
| 新增 | `lf_pos_craft_praise_balance` | CoverageSynthesizer | 正面工艺簇：表演/编剧/导演夸赞，尾部加权并抑负面。 |
