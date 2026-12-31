# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 聚焦Business残差消费/法律/产业市场，并补World地理事件与SciTech自然发现。；PrecisionSurgeon: 三LF保留覆盖并收紧边界：平台需技术语境，科技加商业冲突守卫，赛事需体育动作词共现。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_world_geo_incident_lex` | CoverageSynthesizer | World地理实体+事件权威词共现，避开特有人名。 |
| 新增 | `lf_scitech_natural_discovery_lex` | CoverageSynthesizer | Sci/Tech自然发现/考古生物科研，强科学词共现。 |
| 新增 | `lf_business_market_industry_lex` | MicroRepair | 增加体育/科技/宏观地缘语境守卫，无商业核心词时弃权。 |
| 新增 | `lf_business_consumer_money_lex` | CoverageSynthesizer | Business消费价格/零售金钱线索，双词共现阈值。 |
| 新增 | `lf_business_legal_labor_lex` | CoverageSynthesizer | Business法律监管与劳动雇佣，强词+弱词共现。 |
