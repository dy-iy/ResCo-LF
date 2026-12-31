# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: Business语篇词表×2、World涉外政治模式、SciTech发现词、Sports赛事词，覆盖四类残差。；PrecisionSurgeon: 三支 LF 保留但收紧边界：剔除平台公司动作、政治/科技/财经/疫情串扰与体育场馆类误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_athlete_competition` | CoverageSynthesizer | 瞄准运动员/比赛结果子簇：项目赛事强词+通用比赛词组合，弱词需三重。 |
| 新增 | `lf_business_career_advice` | CoverageSynthesizer | 瞄准职场/管理建议子簇：两处职场词或标题进行文即投Business。 |
| 新增 | `lf_world_foreign_politics` | CoverageSynthesizer | 瞄准涉外政治/灾难子簇：外国地名+政府或伤亡事件词，排除体育词。 |
| 新增 | `lf_business_money_economy` | CoverageSynthesizer | 瞄准企业/经济/消费残留簇：词边界计数≥3或2词+货币语境投Business。 |
| 新增 | `lf_scitech_science_terms` | CoverageSynthesizer | 瞄准自然/科研发现子簇：强科学词两处或用强词+弱线索复合判断。 |
