# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负类服务等待、失望尾部、虚高价格三类，正类超预期与短评强正向两类，采用3条语篇词库+2条模式。；PrecisionSurgeon: 收紧三类LF的否定/条件/比较守卫，扩展负面词表并处理词前否定

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_return` | PrecisionSurgeon | 排除假设/过去love语境与‘推荐给他人’，暂时期望回访 |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 扩展否定词表，处理词前否定，加尾部强负面比较守卫 |
| 新增 | `lf_neg_service_wait_lex` | CoverageSynthesizer | 负类服务等待簇：语篇词库加权，尾部与转折后负向线索净胜才投0 |
| 新增 | `lf_pos_short_strong_lex` | CoverageSynthesizer | 正类短评强正向：短文本高置信正词且无否定/负向冲突。 |
| 新增 | `lf_neg_hype_value_pattern` | CoverageSynthesizer | 负类虚高/价格簇：模式识别不值、过度炒作、不再回访与跳过。 |
| 新增 | `lf_neg_letdown_tail_lex` | CoverageSynthesizer | 负类混合失望簇：尾部转折词库，识别先扬后抑与反问否定。 |
| 新增 | `lf_pos_exceed_expectation_pattern` | CoverageSynthesizer | 正类超预期簇：期望超越、反转推荐与反驳低分评论模式。 |
