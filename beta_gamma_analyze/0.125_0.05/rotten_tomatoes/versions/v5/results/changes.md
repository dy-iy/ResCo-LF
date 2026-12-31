# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 负类召回落后：新增3条负类词典/模式规则、2条正类褒奖结构规则，针对残差簇中“电影肤浅/结局草率/电影化改编失败”和“小片褒奖”等语义。；PrecisionSurgeon: 三个LF边界收紧：软性修饰、比较句与转折后无佐证不计正；去双重否定与过宽短语误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_lexicon_v2` | CoverageSynthesizer | 负类净极性词典，转折词后与尾段权重加倍，覆盖通用贬评 |
| 新增 | `lf_pos_lexicon_v2` | CoverageSynthesizer | 正类通用褒义词典，转折后加权以识别“但有亮点”式评论 |
| 新增 | `lf_pos_subtle_praise_pattern` | CoverageSynthesizer | 正类：反讽否定式褒奖（hard not to、can't help but、wait until you） |
| 新增 | `lf_neg_slight_film_adj` | CoverageSynthesizer | 负类：修饰词+影片名词的“浅薄/套路化电影”构造 |
| 新增 | `lf_neg_plot_ending_critique` | CoverageSynthesizer | 负类：结局草率、剧情无进展、片长过长等结构性差评模式 |
