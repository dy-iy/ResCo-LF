# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负类召回偏低：新增负向词典平衡、贬损放弃式、未达标结构三类；正向补工艺赞誉与温和推荐句式。；PrecisionSurgeon: 三支正向LF均保留并收紧边界，处理否定、转折、混合评价与反讽。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_dismissal_phrase` | CoverageSynthesizer | 负类：短评式放弃/不值一看/浪费/走向失败等固定贬损表述 |
| 新增 | `lf_neg_lexicon_balance_v2` | CoverageSynthesizer | 负类：贬义词净分+转折后尾段加权，处理否定弱化 |
| 新增 | `lf_pos_craft_praise` | CoverageSynthesizer | 正类①/②簇：聚焦工艺、优雅、扎实作品与表演层面的赞誉表达 |
| 新增 | `lf_neg_not_quite` | CoverageSynthesizer | 负类：未达成/不奏效结构+强褒词缺失守卫，覆盖中性克制差评 |
| 新增 | `lf_pos_modest_watchable` | CoverageSynthesizer | 正类①簇：易看、耐人回味、低调惊喜与保留式肯定句式 |
