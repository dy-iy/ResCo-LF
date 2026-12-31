# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 补ham三类残差：笑声/口语、私人类问句、话语标记；补spam账单铃声与链接商业模板。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_bulk_billing_spam` | CoverageSynthesizer | 群发账单/铃声/自动模板短语→spam，覆盖付费推广残差。 |
| 新增 | `lf_discourse_slang_ham` | CoverageSynthesizer | 多口语功能词组合且无链接短码/商业词判ham，覆盖群聊短句。 |
| 新增 | `lf_personal_question_ham` | CoverageSynthesizer | 私人类时态/询问句且无推广/短码→ham，覆盖日常问答。 |
| 新增 | `lf_url_commercial_spam` | CoverageSynthesizer | 含URL且伴随收费/续订/铃声/招揽词或长数字→spam。 |
| 新增 | `lf_laughter_interject_ham` | CoverageSynthesizer | 笑声/感叹词/网络语气无促销时判ham，覆盖长夹杂对话。 |
