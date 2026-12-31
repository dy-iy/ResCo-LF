# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 覆盖残差子簇：泛化负评、喜剧/短句否定、'real/heart/手工赞语'正评与'actually has a brain'式赞语；转折加权词典+短小否定模式互补。；PrecisionSurgeon: 三个LF删除均为负收益，全部保留并加转折/比较/修饰守卫以去误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_lexicon_praise` | CoverageSynthesizer | 正类：转折后与文末加权净褒义，覆盖长篇泛化好评 |
| 新增 | `lf_neg_lexicon_turn` | CoverageSynthesizer | 负类：转折后与文末加权净负极性，抑制泛化正词 |
| 新增 | `lf_neg_not_enough_pattern` | CoverageSynthesizer | 负类：isn't funny/doesn't work/no chemistry 否定短板 |
| 新增 | `lf_neg_shortfall_pattern` | CoverageSynthesizer | 负类：'too many/falls flat/could've been'等未达预期结构 |
| 新增 | `lf_pos_craft_verdict` | CoverageSynthesizer | 正类：real heart/well directed/actually has a brain 手工赞语 |
