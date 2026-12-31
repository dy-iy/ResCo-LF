# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 负面补失望、拖沓、劝退指令；正面补推荐再看、表演制作褒奖；均为尾段加权词库配合模式规则；PrecisionSurgeon: 删强赞误触LF；收紧否定评价的他人归因/转折守卫；排除非评价性贬义词组。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_pacing_plot_lex` | CoverageSynthesizer | 负面：无聊拖沓、情节崩坏、可预测等节奏抱怨尾段加权 |
| 新增 | `lf_pos_watch_recommend_lex` | CoverageSynthesizer | 正面：推荐观看、愿意重看、惊喜有趣等尾段加权 |
| 新增 | `lf_neg_craft_disappoint_lex` | CoverageSynthesizer | 负面：尾部加权统计失望、制作粗糙、未达预期等净负分 |
| 新增 | `lf_pos_performance_praise_lex` | MicroRepair | 加否定/转述与结论性负面词守卫，收紧褒词误判 |
| 新增 | `lf_neg_warning_imperative` | CoverageSynthesizer | 负面：劝退祈使句（别费心、避开、不推荐、别错过反而上当） |
