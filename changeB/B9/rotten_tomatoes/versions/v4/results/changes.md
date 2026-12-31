# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负面召回落后，3条负面(条件劝退/拖沓/弱化短语)+2条正面(含蓄推荐/短语词典)，转折尾段加权互补。；PrecisionSurgeon: 收紧三处LF的词边界：否定作用域、转折后置判定与通用对比/让步守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_balance_twist` | PrecisionSurgeon | 避开poor man's习语、less…than对比与if让步，补中性正向词 |
| 修改 | `lf_pos_praise_pattern_v2` | PrecisionSurgeon | 加转折后负尾、how about/instead of反讽与‘most…thing’误配守卫 |
| 新增 | `lf_pos_tempered_praise` | CoverageSynthesizer | 正面：含蓄推荐(not too bad/significantly better/at least)，补cluster1 |
| 新增 | `lf_pos_phrase_lexicon` | CoverageSynthesizer | 正面：推荐质感短语词典+尾段加权+否定消解，扩正类覆盖 |
| 新增 | `lf_neg_overlong_static` | CoverageSynthesizer | 负面：时长拖沓与原地打转(too long/goes nowhere/分钟)，补cluster1/2 |
| 新增 | `lf_neg_diminish_phrase_lex` | CoverageSynthesizer | 负面：弱化贬义短语+转折尾段加权，补隐性差评 |
