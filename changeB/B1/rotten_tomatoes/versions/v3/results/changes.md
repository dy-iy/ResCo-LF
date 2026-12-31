# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补负类低召回：净极性否定加权词表、贬斥短语、工艺批评；另补正类净极性对冲与赞语归属。；PrecisionSurgeon: 收紧三个LF的否定/反讽/语境守卫，避免孤立褒贬词误判。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_lexicon_balance_v2` | CoverageSynthesizer | 负类：转折后与结尾加权、否定翻转的净负极性评分 |
