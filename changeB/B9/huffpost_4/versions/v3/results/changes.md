# v1 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补World冲突与官方事件、Business创始人及就业经济、Sci/Tech平台科研残差，采用模式匹配和词典计数；PrecisionSurgeon: 三项 LF 删除收益皆为负，保留并加通用语境守卫：赛事/项目词加商业政治科技否定，外交词加财经体育排除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_diplomacy` | PrecisionSurgeon | 加财经预算与体育语境排除，ambassador 收紧为外交/公益搭配 |
| 修改 | `lf_sports_play` | PrecisionSurgeon | 排除财经/科技/政治/疫情语境，抑制比喻与跨界赛事报道误伤 |
| 新增 | `lf_tech_platform_and_science` | CoverageSynthesizer | Sci/Tech平台与科研：社媒网络+科学强词，避开业务冲突 |
| 新增 | `lf_business_labor_market_lex` | CoverageSynthesizer | Business就业经济：就业/工人/wall st等商业词组至少计数2 |
| 新增 | `lf_world_geopolitical_events` | CoverageSynthesizer | World冲突/外交残差：外国地名+导弹/抗议/逮捕等事件词 |
| 新增 | `lf_world_authority_unrest` | CoverageSynthesizer | World治安残差：官方或警方来源词+伤亡、逮捕、权利等词 |
| 新增 | `lf_business_founder_profile` | CoverageSynthesizer | Business人物档案：创始人或Women in Business+公司词 |
