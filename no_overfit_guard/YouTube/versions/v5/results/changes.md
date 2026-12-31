# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 优先补 ham 短评/问句/主观观点；spam 补全角或间隔网址、价格电话与问卷诈骗。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_benign_no_promo` | CoverageSynthesizer | 覆盖短小无推广、无数字的纯评论/表情，提升 ham 召回。 |
| 新增 | `lf_commercial_numeric_solicit` | CoverageSynthesizer | 价格列表、长数字串及问卷在家赚钱话术判 spam。 |
| 新增 | `lf_obfuscated_or_spaced_url` | CoverageSynthesizer | 识别全角、间隔域名或反斜杠混淆链接的垃圾推广。 |
| 新增 | `lf_opinion_stance_no_promo` | CoverageSynthesizer | 第一人称观点/评价且无推广数字，覆盖反思型 ham。 |
