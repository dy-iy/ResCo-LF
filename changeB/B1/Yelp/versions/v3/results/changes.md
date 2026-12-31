# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负类召回严重滞后：4条候选瞄准负类残差（尾部净极性、拒绝短语、投诉叙事、关店低星），1条补正类尾部极性；PrecisionSurgeon: 三个正向LF均保留，增加否定/转折/终局负面守卫并收紧触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_lexicon_tail` | CoverageSynthesizer | 正类残差簇0/1/2：尾部加权净正极性+否定翻转，限长防混合 |
