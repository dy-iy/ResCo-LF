# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 本轮主攻ham残差：用个人闲聊词、无促销问句、私人协调短语三条高精度ham规则，辅以URL促销与成人收费两条spam互补。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_question_no_promo` | CoverageSynthesizer | 短中文本无URL/促销/长数字，含问句或第一人称则判ham。 |
