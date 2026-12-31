# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 4条ham候选瞄准口语会话、私情、第一人称叙事与祝愿子簇；1条spam候选瞄准紧急现金诱导。各有覆盖。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_informal_banter` | CoverageSynthesizer | ham：口语俚语、语气词密集且无电话、链接或推广词。 |
| 新增 | `lf_ham_first_person_narrative` | CoverageSynthesizer | ham：第一人称日常叙事句，无号码、链接或商业词。 |
| 新增 | `lf_spam_urgent_cash_offer` | CoverageSynthesizer | spam：紧急取现、奖金或代金券，搭配长号码或金额。 |
| 新增 | `lf_ham_wellbeing_wish` | CoverageSynthesizer | ham：祝福、关心、问候短语，排除抽奖和推广词。 |
