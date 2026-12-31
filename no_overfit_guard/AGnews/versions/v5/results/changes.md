# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 优先补World低召回：外交/政府词典+通讯社结构；另补Business财务、Sci/Tech太空网络、Sports球队赛季。；PrecisionSurgeon: 收紧科技/商业/体育 LF 边界，增加语境守卫与词边界匹配

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_team_season_lex` | CoverageSynthesizer | Sports：球队/赛季/教练/联赛线索，排除商业政治科技。 |
| 新增 | `lf_tech_space_web_lex` | CoverageSynthesizer | SciTech：太空/网络/设备线索，排除商业体育政治。 |
| 新增 | `lf_world_geopol_lex` | CoverageSynthesizer | World低召回：外交/政府多词线索，负向排除体育商业科技。 |
| 新增 | `lf_world_agency_gov` | CoverageSynthesizer | World结构：通讯社+政府/国际词，排除商业体育科技。 |
| 新增 | `lf_biz_corp_fin_lex` | CoverageSynthesizer | Business财务：多词净线索+交易词，排除其他类。 |
