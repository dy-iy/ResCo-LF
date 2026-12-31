# v2 → v3

本轮决策：修改 LF。CoverageSynthesizer: 主攻负面召回：净极性、尾段转折、房态问题与不满短语；PrecisionSurgeon: 两LF提供删除与收紧候选；词袋LF加否定感知和负面词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 否定感知计数并扩展通用负面词，保留覆盖 |
