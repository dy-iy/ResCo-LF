# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差：占位对话、道歉、个人计划、da/know；补一条www账单spam

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_placeholder_convo_ham` | CoverageSynthesizer | 占位符&lt;#&gt;配合对话词，排除推广，投ham |
| 新增 | `lf_firstperson_plan_ham` | CoverageSynthesizer | 第一人称+个人计划词且无数字链接推广，投ham |
| 新增 | `lf_apology_personal_ham` | CoverageSynthesizer | 道歉/自责表达且无推广词，投ham |
| 新增 | `lf_da_know_ham` | CoverageSynthesizer | let know/i know或da伴随确认词，投ham |
| 新增 | `lf_www_billing_spam` | CoverageSynthesizer | www/链接伴随账单/续费/铃声词，投spam |
