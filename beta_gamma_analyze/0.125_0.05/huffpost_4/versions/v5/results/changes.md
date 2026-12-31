# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 本轮主攻Business职业/领导/经济残差，辅以World危机治理与SciTech自然考古。；PrecisionSurgeon: 收紧外交/体育/科技触发条件，排除商业、体育与暴力语境；外交另给删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_biz_economy_workforce_lex` | CoverageSynthesizer | Business经济就业宏观残差；经济/企业/就业词净分并尾部加权。 |
| 新增 | `lf_world_crisis_governance_lex` | CoverageSynthesizer | World危机治理残差；灾难/疫情/冲突/政府词净分，避免商业体育词。 |
| 新增 | `lf_scitech_nature_archaeology_lex` | CoverageSynthesizer | SciTech自然考古发现残差；物种/化石/博物馆/研究归因词净分。 |
| 新增 | `lf_biz_question_advice_struct` | CoverageSynthesizer | Business疑问式建议文体；问句+第二人称/商业词，覆盖领导力职场长文。 |
| 新增 | `lf_biz_career_leadership_lex` | CoverageSynthesizer | Business职业领导咨询残差；职业/管理/增长词净分，排除体育国际科技干扰。 |
