# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 残差为混合长评：3条负向（失望/踩雷/浪费潜力）+2条正向（瑕不掩瑜/温和认可），词表+尾部加权；PrecisionSurgeon: 三 LF 均删差为负,定向收紧边界:补词边界、否定/转折守卫、条件与主旨守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 加否定前缀与but转折降权，扩负词，尾段负判决弃权 |
| 新增 | `lf_pos_mild_endorsement_balance` | CoverageSynthesizer | 1类：温和认可+无严厉负面+尾部非负，覆盖好中带批评论 |
| 新增 | `lf_neg_engagement_failure` | CoverageSynthesizer | 0类：第一人称厌恶与观看中断短语，精准抓踩雷评论 |
