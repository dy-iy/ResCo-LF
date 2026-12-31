# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: Business宏观消费与并购、科技在线服务、World机构与通讯社、体育教练队词表互补覆盖；PrecisionSurgeon: 修复子串误匹配，收紧商业/体育/科技语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 词边界消除mistake等误触，纯科技并购无财务数字时弃权 |
| 新增 | `lf_tech_online_services` | CoverageSynthesizer | Sci/Tech：在线服务/移动/网络设备，排融资词 |
| 新增 | `lf_sports_team_coach` | CoverageSynthesizer | Sports：教练/联赛/阵容词+队赛词，排财务词 |
| 新增 | `lf_world_agency_official` | CoverageSynthesizer | World：通讯社电头+政府/冲突机构表述 |
| 新增 | `lf_business_deal_money` | CoverageSynthesizer | Business：金额+并购/和解/股份交易动作组合 |
