# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 全部瞄准0类负向残差簇：尾部判决、服务叙事、价格价值、混合失望、数字摩擦结构；侧重4条lexicon_balance加1条结构规则。；PrecisionSurgeon: 收紧正面对比与服务守卫，修复find better和can't recommend误伤；删除候选备选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_contrast_lexicon` | PrecisionSurgeon | 增加强负向与末段守卫，避免负评中孤立的正面词触发 |
| 新增 | `lf_neg_numeric_grievance_struct` | CoverageSynthesizer | 0类数字摩擦结构：金额、等待时长、里程等数字加第一人称加投诉动词 |
| 新增 | `lf_neg_service_narrative_lex` | CoverageSynthesizer | 0类服务摩擦簇：told/asked/manager/waited/分钟等叙事投诉信号压倒正词 |
| 新增 | `lf_neg_tail_verdict_lex` | CoverageSynthesizer | 0类：结尾35%出现不回访、不值得、回避等判决性负面压倒前文赞誉 |
| 新增 | `lf_neg_price_value_lex` | CoverageSynthesizer | 0类价格价值簇：涉及价格和金额且出现不划算、宰客等价值否定 |
