# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 覆盖World伤亡外交、Sports团队、Business宏观贸易、Sci/Tech科研数码残差，采用多词组阈值互补。；PrecisionSurgeon: 三LF均保留并收紧边界：加入商业/金融语境与广告/产品语义守卫，减少跨领域误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_team_context` | CoverageSynthesizer | 针对Sports赛季/球队/教练等残差，多个体育词共现才投票 |
| 新增 | `lf_world_casualty_diplomacy` | CoverageSynthesizer | 针对World伤亡报道与外交部长/峰会子簇，双线索阈值提精度 |
| 新增 | `lf_business_macro_survey` | CoverageSynthesizer | 针对Business宏观调查/资本开支子簇，强指标加语境 |
| 新增 | `lf_tech_science_digital` | CoverageSynthesizer | 针对Sci/Tech科研生物/太空与数码媒体残差，强科技词 |
| 新增 | `lf_business_trade_policy` | CoverageSynthesizer | 针对Business贸易WTO/反倾销/关税子簇，贸易词组合 |
