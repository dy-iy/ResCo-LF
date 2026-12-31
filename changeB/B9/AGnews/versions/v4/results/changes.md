# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖Business零售消费与WTO、Sports球队教练与冲突事件、World官方伤亡、Sci/Tech网络服务与游戏。；PrecisionSurgeon: 收紧科技/政治/交易LF的业务与科技边界，避免误触发

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_politics` | PrecisionSurgeon | 排除游戏/市场/商业事件，收紧总统等宽泛触发 |
| 新增 | `lf_scitech_web_online_game` | CoverageSynthesizer | 瞄准Sci/Tech网络服务与游戏残差，避免与体育game混淆。 |
| 新增 | `lf_world_officials_casualties` | CoverageSynthesizer | 瞄准World官方伤亡残差，要求伤亡/军事词与政府官方词共现。 |
| 新增 | `lf_biz_retail_consumer_lex` | CoverageSynthesizer | 瞄准Business零售消费残差，用零售/消费多词共现判别。 |
| 新增 | `lf_sports_incident_league` | CoverageSynthesizer | 瞄准Sports冲突/禁赛残差，排除军事战争语境。 |
| 新增 | `lf_sports_team_coach_lex` | CoverageSynthesizer | 瞄准Sports球队/教练残差，要求球队角色与赛果词共现。 |
