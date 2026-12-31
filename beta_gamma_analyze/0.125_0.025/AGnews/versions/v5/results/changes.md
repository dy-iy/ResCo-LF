# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补Business低召回：高管变动、贸易监管、裁员重组；另补World外交机构与Sports场外处罚。；PrecisionSurgeon: 收紧三条LF边界：子串误匹配改词边界，增加商业/技术语境守卫，避免科技股与产品报道串类。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 改词边界修stake误配，删交易所ticker强触发，加产品/航天守卫 |
| 新增 | `lf_sports_offfield_discipline` | CoverageSynthesizer | 覆盖Sports禁赛、斗殴、伤病、交易等场外与阵容子簇。 |
| 新增 | `lf_world_diplomacy_institutions` | CoverageSynthesizer | 覆盖World联合国、外交使团、反对派/软禁等国际政治子簇。 |
| 新增 | `lf_biz_trade_regulation` | CoverageSynthesizer | 覆盖Business贸易制裁、关税、FDA监管等贸易监管子簇。 |
| 新增 | `lf_biz_labor_restructuring` | CoverageSynthesizer | 瞄准Business裁员、重组、航空/养老金成本削减子簇。 |
