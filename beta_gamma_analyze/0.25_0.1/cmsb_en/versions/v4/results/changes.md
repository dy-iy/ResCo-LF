# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 优先补1类：免责声明+贬损、男女群体贬低；0类补正面引语与中性疑问。；PrecisionSurgeon: 修复两个非性别歧视LF的误报边界，补全侮辱与角色排斥守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_nonsexist_link_women_topic` | PrecisionSurgeon | 归一化撇号并补全否定、运动排斥和免责声明守卫。 |
| 修改 | `lf_new_nonsexist_realitytv_comment` | PrecisionSurgeon | 补全侮辱词、厨房角色和物化词守卫，避免把歧视当非歧视。 |
| 新增 | `lf_new_sexist_disclaimer_claim` | CoverageSynthesizer | 瞄准免责声明后接性别贬损的性歧文本，避开暴力词 |
| 新增 | `lf_new_sexist_men_negative_gen` | CoverageSynthesizer | 捕获对男性群体的负面概括与反讽表述 |
| 新增 | `lf_new_sexist_women_negative_gen` | CoverageSynthesizer | 捕获对女性群体的负面概括及女性能力贬低 |
