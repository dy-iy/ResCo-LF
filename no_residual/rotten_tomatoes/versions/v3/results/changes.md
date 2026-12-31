# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对双类补全覆盖：3条负面（工艺失败、淡赞转折、不推荐模式）+2条正面（结尾加权极性、工艺细节赞美）。；PrecisionSurgeon: 收紧受众好评的否定/比较/贬义守卫，并为词情绪LF补充通用否定、弱化、反讽与正向词边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_balance` | PrecisionSurgeon | 扩展否定跨度并加弱化、限定、存疑守卫及强贬义词 |
| 新增 | `lf_new_pos_praise_tail` | CoverageSynthesizer | 正面：宽正词表+转折后/结尾加权，含短句正向规则。 |
| 新增 | `lf_new_pos_craft_praise` | CoverageSynthesizer | 正面：表演/剧本/导演工艺赞美短语与高超评价结构。 |
| 新增 | `lf_new_neg_faint_contrast` | CoverageSynthesizer | 负面：淡赞+限制转折、明确怀疑/无亮点结构。 |
| 新增 | `lf_new_neg_craft_fail` | CoverageSynthesizer | 负面：工艺失败/空洞类词群，带否定与正面护栏。 |
