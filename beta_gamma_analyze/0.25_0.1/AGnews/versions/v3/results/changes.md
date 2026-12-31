# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准Business零售/股市/债务与Sports球队人事、Sci/Tech消费数码残差子簇，采用多线索阈值与强词共现互补覆盖。；PrecisionSurgeon: 收紧三个LF边界：排除非金融takeover与科技公司财报干扰，增加商业语境守卫，剔除卫星歧义语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 改词边界匹配并排除非金融takeover及纯科技公司财报语境。 |
| 新增 | `lf_tech_consumer_digital` | CoverageSynthesizer | Sci/Tech消费电子/游戏硬件子簇，产品强词加财务护栏 |
| 新增 | `lf_sports_team_personnel` | CoverageSynthesizer | Sports教练阵容/球队人事子簇，需体育语境共现 |
| 新增 | `lf_business_finance_markets` | CoverageSynthesizer | Business股市投资者线索，强证券词组合加金额语境 |
| 新增 | `lf_business_retail_consumer` | CoverageSynthesizer | Business零售消费/假日购物长尾，锚词加多线索阈值 |
