# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类定中贬义、否定批评、短评判定；正类定中褒义与情感净分转折加权；PrecisionSurgeon: 三LF收紧边界：词表加否定域与转折加权；受众词加弱化/转折/负面守卫；否定短语去歧义

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_balance` | PrecisionSurgeon | 转折尾句加权、否定域计分,取消单弱正词放行 |
| 新增 | `lf_neg_short_verdict_dismissal` | CoverageSynthesizer | 负类：短评只含贬义评价词即判负，遇未否定褒词或not bad弃权 |
| 新增 | `lf_pos_attributive_quality` | CoverageSynthesizer | 正类：褒义形容词修饰影片/首作/喜剧名词，拒含贬词文本 |
| 新增 | `lf_neg_negation_critique` | CoverageSynthesizer | 负类：否定/失败/缺乏/太慢冗类批评句式，带双重否定保护 |
| 新增 | `lf_pos_lexbalance_affect` | CoverageSynthesizer | 正类：情感体验词净分制，转折后加权并要求净胜两分 |
