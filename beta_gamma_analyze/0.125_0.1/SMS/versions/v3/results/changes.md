# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 聚焦ham残差：数字占位符、简短确认、口语混用、问候私人语境，辅以服务通知式spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ok_got_status_ham` | CoverageSynthesizer | 简短确认/状态词加私人或日程指涉，排除推广词后判ham。 |
| 新增 | `lf_spam_meta_notice` | CoverageSynthesizer | 服务/账单/铃声通知式元信息且带推广动作词判spam。 |
| 新增 | `lf_placeholder_token_ham` | CoverageSynthesizer | 覆盖含匿名数字占位符的私人短信，高精度判ham。 |
| 新增 | `lf_informal_code_ham` | CoverageSynthesizer | 口语/方言混合词净分高且无推广信号时判ham。 |
| 新增 | `lf_greeting_personal_ham` | CoverageSynthesizer | 私人问候加人际词且无营销/金额信号，覆盖问候类ham。 |
