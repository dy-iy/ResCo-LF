# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 重点补Business三类：市场资金流、公司财务语境、金额信号；兼补Sports联赛与Sci/Tech数字媒体。；PrecisionSurgeon: 修正公司行为LF的子串误触（mistake含stake），并为技术、科学LF添加泛商业语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_league_context` | CoverageSynthesizer | 瞄准Sports联赛/球队/赛季语境，强体育词或≥3通用词。 |
| 新增 | `lf_tech_digital_media_context` | CoverageSynthesizer | 瞄准Sci/Tech数字媒体/HTML强标签，排除商业销售干扰。 |
| 新增 | `lf_biz_money_signal_guard` | CoverageSynthesizer | 瞄准Business金额数字信号，排除体育合同误报。 |
| 新增 | `lf_biz_market_flow` | CoverageSynthesizer | 瞄准Business市场资金流，核心词+财经词≥3，跨事件泛化。 |
| 新增 | `lf_biz_corp_finance_context` | CoverageSynthesizer | 瞄准Business公司财务，主体词+金额/交易词≥2。 |
