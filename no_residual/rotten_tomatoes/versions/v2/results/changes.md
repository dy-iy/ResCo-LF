# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 双类均衡补充：否定贬损、双极词典净分、赞许模式、短评正向结构；PrecisionSurgeon: 三名问题LF保留并收紧边界：排除比较、条件、反讽及非影评描述。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_negative_critical_pan` | PrecisionSurgeon | 限定awful等需修饰影片评价对象，排除习语及客观事件名词。 |
| 新增 | `lf_pos_lexicon_balance` | CoverageSynthesizer | 正面：褒义词净分，转折后加权并对否定/贬损短语降权 |
| 新增 | `lf_neg_lexicon_balance` | CoverageSynthesizer | 负面：贬义词净分，转折后加权、程度副词与否定加强 |
| 新增 | `lf_neg_negation_deflation` | CoverageSynthesizer | 负面：without being/isn't original/might as well/too much 等否定贬损 |
| 新增 | `lf_pos_pattern_endorsement` | CoverageSynthesizer | 正面：one of the best/even better/in its own right/successfully 等赞许 |
