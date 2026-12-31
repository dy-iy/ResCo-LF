# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负面残差：转折/中庸失望、不再回访、歇业与Groupon、等待服务叙事、预期落差。以lexicon_balance与pattern互补覆盖。；PrecisionSurgeon: 三项均保留修改：正向词加否定与强负守卫；食品失败收紧泛词；解雇模式弱词避让正向结尾。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_endweighted_lex` | PrecisionSurgeon | 加入否定推荐、强负尾句守卫并扩充负面词，减少褒贬混合误报。 |
| 新增 | `lf_neg_wont_return` | CoverageSynthesizer | 明确表态不再回访/不推荐/跳过该店的负面 |
| 新增 | `lf_neg_wait_narrative` | CoverageSynthesizer | 结合told/asked/分钟信号识别服务等待失败叙事 |
| 新增 | `lf_neg_closed_business` | CoverageSynthesizer | 覆盖歇业/未开门/预约落空与Groupon愤怒负面 |
| 新增 | `lf_neg_contrast_lex` | CoverageSynthesizer | 转折后加权净极性，覆盖中庸失望型负面评论 |
