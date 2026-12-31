# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补足性歧视泛化、欲望刻板、暴力贬低、去人化，以及非歧视批评和口语语篇。；PrecisionSurgeon: 收紧URL/引用两类0票LF：补复数辱词与负面概括守卫，引用触发改为真实引用；并扩充角色刻板模板。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补复数辱词及负面概括/回避模板守卫，可拦截错例与冲突样本 |
| 新增 | `lf_not_sexist_pragmatic_lexicon` | CoverageSynthesizer | 结合非歧视语用线索与约会口语，加权计分投票0 |
| 新增 | `lf_sexist_violent_dehumanize` | CoverageSynthesizer | 瞄准针对女性的暴力威胁与去人化比喻 |
| 新增 | `lf_sexist_generalized_derogation` | CoverageSynthesizer | 瞄准女性概括贬损与“所有女性”刻板，模式匹配 |
