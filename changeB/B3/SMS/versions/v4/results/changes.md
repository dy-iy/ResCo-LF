# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 覆盖ham非正式碎片/道歉感谢/俚语残差，并用URL促销与订阅计费互补spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_subscription_billing_spam` | CoverageSynthesizer | 订阅续费/计费/退订等通知型垃圾短信，投spam。 |
| 新增 | `lf_slang_fragment_ham` | CoverageSynthesizer | 含多个口语缩写且无营销/URL的碎片，投ham。 |
| 新增 | `lf_apology_thanks_ham` | CoverageSynthesizer | 道歉/感谢类私人短信且无推广词，投ham。 |
