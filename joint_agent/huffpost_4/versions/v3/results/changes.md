# v2 → v3

本轮决策：新增 LF。JointAgent: 新增世界2条、科技/商业/体育各1条，并收紧三条问题LF的非目标语境边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_teams_athletes` | JointAgent | 体育类：运动员/教练/强动作线索；或队赛词双现且排除商业 |
| 新增 | `lf_world_crisis_authority_general` | JointAgent | 世界类：灾祸/冲突+官方或国家地理双线索，排除体育语境 |
| 新增 | `lf_tech_digital_social` | JointAgent | 科技类：平台/网络产品+数字内容或隐私安全线索，避开财报商业 |
| 新增 | `lf_business_workplace_growth` | JointAgent | 商业类：企业/职场核心词+成长经营语境，排除政务体育 |
| 新增 | `lf_world_geopolitics_rights` | JointAgent | 世界类：国际/外国+治理权利线索，排除商业体育 |
