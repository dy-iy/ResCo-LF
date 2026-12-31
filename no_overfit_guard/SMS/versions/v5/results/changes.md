# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补足ham残差：观点反思、日程安排、缩写口语、情感私聊；spam页脚披露。；PrecisionSurgeon: 收紧免费与链接推广边界，排除可用性及无URL误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_free_offer` | PrecisionSurgeon | 词边界排除freek及you/am free可用性用法，要求短码或价格 |
| 新增 | `lf_spam_disclosure_footer` | CoverageSynthesizer | 含赞助披露/退订/免责页脚或ltd声明，投spam。 |
| 新增 | `lf_ham_plan_arrangement` | CoverageSynthesizer | 日期时间词与安排动词共现且无促销/长号码，投ham。 |
| 新增 | `lf_ham_abbrev_informal` | MicroRepair | 增加高资费号码、计费率和订阅退订语境守卫，收紧正常判定。 |
| 新增 | `lf_ham_emotion_personal` | CoverageSynthesizer | 情感/亲友词与第一人称共现、无促销词，投ham。 |
