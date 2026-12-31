# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补齐负面中庸评价、混合长评与长评纠纷3条，正向短评与收尾词典2条，主用对比加权词典；PrecisionSurgeon: 三LF均保留，改用通用语境守卫收紧边界，减少误伤与情感反转。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 扩充负面词、否定计数与末段负向守卫。 |
| 新增 | `lf_neg_mediocrity_phrase` | CoverageSynthesizer | 中庸/未达预期短语直指负面，覆盖just ok类残差 |
| 新增 | `lf_pos_short_enthusiasm` | CoverageSynthesizer | 短评强正面词+感叹号，先排除否定与中庸/转折 |
| 新增 | `lf_neg_structural_complaint` | CoverageSynthesizer | 长评服务纠纷叙事：摩擦线索计数+强负面+疑问/转折/金额 |
| 新增 | `lf_pos_contrast_lexicon` | CoverageSynthesizer | 收尾段正面加权词典，净正明显才投票，补正向长评 |
