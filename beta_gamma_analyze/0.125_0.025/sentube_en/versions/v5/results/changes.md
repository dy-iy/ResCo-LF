# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准non-spam残差，新增净极性、首人称拥有、转折评价、参数陈述与短反应候选；PrecisionSurgeon: lf_channel_promotion 验证精度为0且删除增益为正，误伤两类非推广语境，建议删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | 验证精度0，delete_delta_q>0；错例为反讽辩解与正常分享，难以通用收紧。 |
| 新增 | `lf_opinion_netpolarity_lexicon` | CoverageSynthesizer | 产品语境内正负评价净极性，排除广告链接与赠品 |
| 新增 | `lf_first_person_ownership` | MicroRepair | 新增通用域名/网址守卫，屏蔽含站外链接的虚假获赠话术 |
| 新增 | `lf_short_product_reaction` | CoverageSynthesizer | 短文本中产品赞叹或喜好反应，排除广告提问 |
