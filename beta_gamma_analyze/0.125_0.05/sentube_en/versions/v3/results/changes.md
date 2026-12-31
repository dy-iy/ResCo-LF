# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻non-spam长评论（产品/车辆闲聊）与spam搜索引流/混淆链接两个残差子簇；PrecisionSurgeon: 收紧两处 LF 边界：频道引导须带推广语境并排除转述；评论称赞须排除赠品/链接语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_channel_promotion` | PrecisionSurgeon | 仅在带订阅/链接等推广信号且非转述时触发 |
| 修改 | `lf_review_feedback` | PrecisionSurgeon | 先排除赠品/链接/搜索引流语境，避免把广告中的称赞判正常 |
| 新增 | `lf_obfuscated_link_cta` | CoverageSynthesizer | 抗审查域名混淆(dot/replace)或假中奖站点加行动号召，判spam |
| 新增 | `lf_short_lol_reaction` | CoverageSynthesizer | 短篇含lol/haha等笑声反应且无链接促销，判non-spam |
| 新增 | `lf_product_stance_lexicon` | CoverageSynthesizer | 产品/车辆名词+正负评价词净分，后段加权，判non-spam |
