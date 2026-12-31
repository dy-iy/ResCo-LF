# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准性别歧视类的群体贬低、刻板印象与‘像女孩’贬抑，兼补非性别歧视类正面女性词典与中性性别讨论结构。；PrecisionSurgeon: 修复URL语境、语用词典与引用语境LF的误报边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sexist_misogyny_contempt_lexicon` | CoverageSynthesizer | 词典+反例覆盖厌女蔑视与群体特权论。 |
| 新增 | `lf_not_sexist_positive_women_lexicon` | CoverageSynthesizer | 正面/中性女性词典且排除辱称与贬低，召回非性歧视。 |
| 新增 | `lf_sexist_group_essentializing` | CoverageSynthesizer | 用群组负面本质化模式覆盖女性刻板印象与贬低。 |
