# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 重点补负类：投诉净极性语篇打分、劝退/差评模式、服务摩擦叙事；正类补肯定式背书与净极性总结段。；PrecisionSurgeon: 三个正类LF删除收益均为负，保留并用否定/转折/负面总评守卫收紧边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_lexicon_weighted` | CoverageSynthesizer | 正类净极性：正向词显著多于负面词且结尾段仍偏正才投1，抑制褒贬混合误判 |
