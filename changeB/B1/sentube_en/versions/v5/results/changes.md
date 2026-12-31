# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 覆盖non-spam残差：观点词典、个人立场、短互动、对比评价，并补价格折扣垃圾。；PrecisionSurgeon: 删除低精度LF，并为保留候选加否定/广告守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_opinion_lexicon_balance` | CoverageSynthesizer | 非垃圾长评净极性词典，转折后加权，含垃圾守卫。 |
