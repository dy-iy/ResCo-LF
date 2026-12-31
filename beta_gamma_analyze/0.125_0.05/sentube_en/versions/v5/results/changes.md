# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准non-spam残差(车主/设备日常观点、规格比较、简短认同、带论据评价)，加一条打折码垃圾广告模式。；PrecisionSurgeon: 收紧检索推广与频道推广的触发边界，补充语境守卫，避免日常对话误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_google_search_pitch` | PrecisionSurgeon | 弱短语需与导流/促销共现，排除询问、否定和叙事语境 |
| 新增 | `lf_experience_ownership_statement` | CoverageSynthesizer | non-spam:第一人称拥有/使用经历陈述，排除链接赠品 |
| 新增 | `lf_agreement_endorsement_reply` | CoverageSynthesizer | non-spam:短回复赞同/附和/致谢，排除链接与促销词 |
| 新增 | `lf_spec_comparison_discussion` | CoverageSynthesizer | non-spam:带单位或比较词加主观语气，排除促销链接 |
| 新增 | `lf_reasoned_verdict_lexicon` | CoverageSynthesizer | non-spam:长评含因果/转折词与评价词，后段加权净极性 |
