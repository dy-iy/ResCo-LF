# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负类召回严重滞后：4条负类（质量词典/否定失败/微弱褒扬/短评贬抑）+1条正向技艺词典；PrecisionSurgeon: 三LF均保留并收紧边界，处理否定、转折、习语与条件句

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_craft_praise_lexicon` | CoverageSynthesizer | 正类：技艺/审美褒义词典+末段加权，补正向残差簇 |
| 新增 | `lf_neg_short_dismissal` | CoverageSynthesizer | 负类：短评含贬义词且无褒义词即判负，覆盖短句残差 |
| 新增 | `lf_neg_quality_lexicon` | CoverageSynthesizer | 负类：质量贬义词净分+末段与转折后加权，覆盖长评残差 |
