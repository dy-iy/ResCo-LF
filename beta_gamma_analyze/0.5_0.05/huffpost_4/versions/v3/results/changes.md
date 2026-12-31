# v1 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准World/Business/SciTech残差簇，以地缘经济词典与官方归属结构扩召回；PrecisionSurgeon: 三LF加语义守卫：广告/政治语境压制体育，财政商业压制外交。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_diplomacy` | PrecisionSurgeon | 加财政商业守卫及体育语境ambassador守卫，减商业误报。 |
| 新增 | `lf_world_geopolitics_lex` | CoverageSynthesizer | 覆盖World地缘冲突与抗议残差，强线索或双线索命中并排除体育商业 |
| 新增 | `lf_business_economy_lex` | CoverageSynthesizer | 覆盖Business企业经济市场残差，强词或多线索命中并排除科技体育 |
| 新增 | `lf_scitech_research_lex` | CoverageSynthesizer | 覆盖SciTech科研太空数码残差，强词或多词命中并排除商业体育 |
| 新增 | `lf_business_workplace_lex` | CoverageSynthesizer | 瞄准Business裁员招聘职场残差，双短语命中并排除冲突体育语境 |
