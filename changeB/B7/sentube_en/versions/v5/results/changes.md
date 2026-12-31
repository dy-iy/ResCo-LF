# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准0类残差：长评转折观点、占有分享、短赞同、时长体验、指标解释，均加垃圾守卫。；PrecisionSurgeon: 收紧搜索漏斗型推广：去除裸search/it与works弱共现，改为金钱/网址强信号

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_search_funnel_testimonial_spam` | PrecisionSurgeon | 移除裸works/it共现，提升为金钱、网址、引流短语强信号，防误伤正常提问与夸赞 |
| 新增 | `lf_short_approval_non_spam` | CoverageSynthesizer | 短文本中的赞同、惊叹或笑声，覆盖短反应类0类评论。 |
| 新增 | `lf_first_person_possession_non_spam` | CoverageSynthesizer | 匹配第一人称占有或使用某产品，覆盖设备分享类0类评论。 |
| 新增 | `lf_technical_metric_explanation_non_spam` | CoverageSynthesizer | 因果或建议词+技术指标或部件词，覆盖参数解释类0类评论。 |
| 新增 | `lf_contrastive_opinion_non_spam` | CoverageSynthesizer | 覆盖长评中转折+评价的混合观点，带垃圾词守卫，补0类残差。 |
