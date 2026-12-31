# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 针对World政治伤亡、Business劳工与个人财务三大残差簇，辅以SciTech自然起源，混合正则与词典共现规则。；PrecisionSurgeon: 收紧三类LF边界：科技LF去除泛化词并加商业守卫；体育赛事/项目LF加世界·科技·商业语境守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_world_intl_actor` | CoverageSynthesizer | World：地名、政府与外交词同时出现两次及以上即命中，包含教廷语境，补全国际政治残差。 |
| 新增 | `lf_business_labor_work` | CoverageSynthesizer | Business：劳工词和薪资词同时出现两次命中，补上工人薪资与就业报道。 |
| 新增 | `lf_world_incident_casualty` | CoverageSynthesizer | World：伤亡词与官方说法、灾害词同时出现即判为世界新闻，覆盖事件与灾难报道。 |
| 新增 | `lf_scitech_origin_nature` | CoverageSynthesizer | SciTech：研究、发现等强词与自然、古生物、太空词共同出现，覆盖发现报道残差。 |
| 新增 | `lf_business_money_career` | CoverageSynthesizer | Business：个人财务类金钱词与职业、商业语境搭配，覆盖理财与劳动成本类残差。 |
