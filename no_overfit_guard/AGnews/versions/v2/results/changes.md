# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦Business残差，辅以Sports与技术消费线索，采用高精度结构/词典规则；PrecisionSurgeon: 三LF删除均掉分，改用业务/体育/媒体语境守卫收紧边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_politics` | PrecisionSurgeon | 排除企业高管、财经与体育语境中的政治词误触 |
| 新增 | `lf_sports_lex_balance` | CoverageSynthesizer | 体育团队与板球词簇语境加权，覆盖赛事与板球子簇 |
| 新增 | `lf_tech_gadgets_lex` | CoverageSynthesizer | 消费电子与网络服务词组，覆盖科技产品子簇 |
| 新增 | `lf_biz_market_lex` | CoverageSynthesizer | 市场与宏观词汇加权净分，覆盖美元/油价/股市 |
| 新增 | `lf_biz_stock_move` | CoverageSynthesizer | 股价涨跌与指数表述模式，补充商业动态召回 |
