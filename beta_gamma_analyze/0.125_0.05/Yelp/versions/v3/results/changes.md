# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负类召回领先缺口：以语篇加权否定词典、中庸贬义短语、投诉叙事结构补负类，另两条正类长文/短文覆盖；PrecisionSurgeon: 三 LF 删除收益均为负，全部改为收紧边界：加人群限制、子摊位避雷、假设性喜爱与强负面尾部守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_short_endorsement` | CoverageSynthesizer | 正类短文：“the best”类超短感叹与无负面线索的短评 |
| 新增 | `lf_neg_complaint_narrative` | CoverageSynthesizer | 负类：长文投诉叙事（told/asked/manager/minutes等）叠加负面词 |
| 新增 | `lf_neg_lexicon_discourse` | CoverageSynthesizer | 负类：长文否定词典，尾段与转折后加权，至少3分净差 |
| 新增 | `lf_neg_mediocre_framing` | CoverageSynthesizer | 负类中庸贬义子簇：just ok/not impressed/expected better等短语组合 |
| 新增 | `lf_pos_lexicon_discourse` | CoverageSynthesizer | 正类长文：正向词典尾段加倍，覆盖褒贬混合后正向结论 |
