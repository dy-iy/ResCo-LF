# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补缺Business低召回：能源公司、银行信贷、FDA药品；World：灾害伤亡、外交斡旋。；PrecisionSurgeon: 收紧三LF子串误触发，加词边界与领域守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 改词边界排除Sharipov与mistake，交易所需配其他商业词 |
| 新增 | `lf_world_disaster_casualties` | CoverageSynthesizer | World：自然灾害、矿难爆炸及伤亡救援报道 |
| 新增 | `lf_biz_energy_oil_companies` | CoverageSynthesizer | Business：油气能源公司、产量价格与交易线索 |
| 新增 | `lf_world_diplomacy_state` | CoverageSynthesizer | World：外长国务卿、国际会议、人权与外交斡旋 |
| 新增 | `lf_biz_fda_drug_safety` | CoverageSynthesizer | Business：FDA、药品审批与药品安全监管报道 |
