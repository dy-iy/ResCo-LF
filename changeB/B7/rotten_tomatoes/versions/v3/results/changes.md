# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类召回：加权净极性/否定质量/贬斥判决；正类：工艺美学与推荐措辞；PrecisionSurgeon: 三个LF均保留但收紧边界：补否定/转折/假设守卫，降低误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_balance` | MicroRepair | 扩展否定窗与缩写，加比较/转折守卫并归一重音 |
| 修改 | `lf_pos_acclaim_pattern` | PrecisionSurgeon | 移除truly等泛化词，过滤缺省语境与后置负面 |
| 新增 | `lf_pos_craft_lexicon` | CoverageSynthesizer | 正类工艺美学净极性，需净胜2分 |
| 新增 | `lf_pos_watchable_praise` | CoverageSynthesizer | 正类推荐与轻松可看类温和褒扬 |
| 新增 | `lf_neg_net_lexicon_weighted` | CoverageSynthesizer | 负类长评净极性，转折后段双加权 |
| 新增 | `lf_neg_quality_negation` | CoverageSynthesizer | 负类否定质量：不好笑/不奏效/不温不火 |
| 新增 | `lf_neg_dismissive_verdict` | CoverageSynthesizer | 负类定论短语：a mess/a bore/别看了类 |
