# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补足商业(监管/医药/就业)、体育团队动态与科技通信安全残差；PrecisionSurgeon: 三处修改均以收紧边界为主：整词匹配、语境守卫与设备词精简。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 改整词匹配，消除mistake等子串误触 |
| 新增 | `lf_sports_team_league_news` | CoverageSynthesizer | 体育：教练/赛季/联赛+解雇伤病交易，补团队动态 |
| 新增 | `lf_scitech_telecom_security` | CoverageSynthesizer | 科技：电信/网络/安全/垃圾邮件+在线服务，补通信安全 |
| 新增 | `lf_business_pharma_drug` | CoverageSynthesizer | 商业：FDA/药物/临床+公司股票，覆盖医药商业报道 |
| 新增 | `lf_business_labor_employment` | CoverageSynthesizer | 商业：裁员/就业/工会+企业经济词，补劳动市场残差 |
