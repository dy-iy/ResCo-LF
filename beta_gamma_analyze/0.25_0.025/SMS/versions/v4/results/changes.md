# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差：闲谈、问询、道歉三类；辅以链接中奖与资费订阅spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_informal_chat_ham` | CoverageSynthesizer | 覆盖ham非正式闲谈：多个口语标记且无链接/数字/促销。 |
| 新增 | `lf_premium_rate_spam` | CoverageSynthesizer | 覆盖spam资费订阅：扣费/订阅/费率词配长数字或短码。 |
| 新增 | `lf_ask_remember_ham` | CoverageSynthesizer | 覆盖ham问询规划：ask/remember/any luck配人称代词，无促销。 |
| 新增 | `lf_lucky_url_spam` | CoverageSynthesizer | 覆盖spam链接中奖引流：URL与中奖/惊喜/索取同现。 |
| 新增 | `lf_apology_hope_ham` | CoverageSynthesizer | 覆盖ham道歉与祝愿：im sorry/im free/i hope等个人情感。 |
