# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准女性负面泛化、女性贬称与暴力贬低，及中性讨论/积极尊重类非性别歧视。；PrecisionSurgeon: 修URL非性别歧视LF的误判（增屏蔽词/贬损搭配守卫）；修侮辱词LF误伤年龄短语；删除零覆盖LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_new_sexist_female_negative_label` | CoverageSynthesizer | 女性主体+负面谓词，区分辱骂与中性 |
