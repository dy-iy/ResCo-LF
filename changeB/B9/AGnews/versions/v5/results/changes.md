# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准Business与Sports落后类残差：财务语境词汇、并购金额模式、得分数据行、联赛阵容词、科研与HTML标题结构。；PrecisionSurgeon: 收紧技术/商业语境，排除科技并购误报，世界伤亡加产品/网络守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_statline` | CoverageSynthesizer | Sports：数字+points/rebounds等统计行，配比赛语境词 |
| 新增 | `lf_biz_corporate_context` | CoverageSynthesizer | Business：财务核心词与公司语境词共现，避免仅靠公司名误判 |
| 新增 | `lf_scitech_research_device` | CoverageSynthesizer | Sci/Tech：HTML标题标记+技术词，或科研与设备词汇簇 |
| 新增 | `lf_sports_league_roster` | CoverageSynthesizer | Sports：季后赛、阵容、位置词等联赛语篇线索组合 |
| 新增 | `lf_biz_deal_currency` | CoverageSynthesizer | Business：并购或交易动词+金额单位+公司实体后缀共现 |
