# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 主攻非垃圾闲聊残差簇：个人偏好、笑语气、短回复；并补两条垃圾搜索/混淆链接泛化规则。；PrecisionSurgeon: 收紧频道推广触发并排除促销赠品对好评的污染

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_conversational_nonquestion` | CoverageSynthesizer | 短句、非问句、以闲聊开头且无推广词，覆盖0类短回复。 |
| 新增 | `lf_obfuscated_domain_claim` | CoverageSynthesizer | 混淆域名写法或自称从某站获免费物/点链转换，判1类。 |
| 新增 | `lf_search_hype_funnel` | CoverageSynthesizer | 引导站外搜索并伴随夸张收益/秘密/免费话术，判1类。 |
| 新增 | `lf_lol_reaction_casual` | CoverageSynthesizer | 含笑声/表情且无推广词的短评，覆盖0类反应残差。 |
| 新增 | `lf_personal_opinion_lexicon` | CoverageSynthesizer | 含多个第一人称观点线索且无推广词，覆盖0类长闲聊。 |
