# v3 → v4

本轮决策：修改 LF。CoverageSynthesizer: 覆盖负类低召回与正类长评，用工艺批评/个人否定/叙事缺陷/推荐赞美等语篇净极性互补；PrecisionSurgeon: 三个正向LF删后均降分，保留并收紧否定、转述与终局守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_verdict_phrase` | PrecisionSurgeon | 加否定/条件/一次性与终段强负守卫，防反讽误触。 |
