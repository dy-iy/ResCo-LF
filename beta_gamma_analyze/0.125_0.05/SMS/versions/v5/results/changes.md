# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 补ham口语/非商业短信三类，辅以高压数字促销与回拨垃圾两条spam规则

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_informal_address_no_promo_ham` | CoverageSynthesizer | 非正式称呼ur/u等且无链接长数字，覆盖ham短信 |
| 新增 | `lf_casual_contraction_no_promo_ham` | CoverageSynthesizer | 无促销的缩略口语+人称，覆盖ham闲聊残差 |
| 新增 | `lf_ring_call_now_spam` | CoverageSynthesizer | 回拨/按分钟计费+金额短码，精准捕捉spam |
| 新增 | `lf_casual_lex_balance_ham` | CoverageSynthesizer | 口语正词净分+零促销负词，覆盖ham情感闲聊 |
| 新增 | `lf_high_pressure_digit_promo_spam` | CoverageSynthesizer | 长文本+多促销词+数字/链接+感叹，捕捉高压spam |
