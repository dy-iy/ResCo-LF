# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 瞄准Business零售/交易/宏观残差，兼顾Sports赛况与Sci/Tech数码终端。；PrecisionSurgeon: 收紧三处科技/商业LF边界：剔除冲突词并加语境守卫，均保留(删除均降分)

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_team_match` | CoverageSynthesizer | 瞄准Sports赛况子簇，比赛/球队/得分词并排除视频游戏。 |
| 新增 | `lf_tech_digital_device` | CoverageSynthesizer | 瞄准Sci/Tech终端与网络服务子簇，设备/网络词+技术语境。 |
| 新增 | `lf_biz_retail_consumer` | CoverageSynthesizer | 瞄准Business零售消费子簇，零售词+金额/销售词互补。 |
| 新增 | `lf_biz_deal_scale` | CoverageSynthesizer | 瞄准Business交易规模子簇，并购/出售+金额+公司词。 |
| 新增 | `lf_biz_labor_macro` | CoverageSynthesizer | 瞄准Business宏观就业子簇，就业/制造词+经济语境。 |
