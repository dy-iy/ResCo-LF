# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负类：尾部转折负面、温和贬义、服务叙事；正类：长评尾部暖评、短评最高级；PrecisionSurgeon: 收紧否定撤回、正面回访与词典打分边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_mild_underwhelm` | CoverageSynthesizer | 负类cluster2：just ok/not impressed/不值得等温和贬义 |
| 新增 | `lf_pos_short_superlative` | CoverageSynthesizer | 正类cluster0：短评最高级+感叹，无否定/转折 |
| 新增 | `lf_neg_service_narrative` | CoverageSynthesizer | 负类：told/asked/minutes/manager等叙事+强负面词 |
| 新增 | `lf_pos_tail_glow` | CoverageSynthesizer | 正类长评cluster2：结尾段正向加权，容忍正文小抱怨 |
| 新增 | `lf_neg_tail_contrast` | CoverageSynthesizer | 负类cluster1：先褒后贬，转折/结尾段负面加权 |
