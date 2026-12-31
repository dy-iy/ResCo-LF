# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准negative落后类：混合长评尾段转折、脏乱设施、失望预期、多点投诉、餐饮amenity抱怨；用尾段加权净极性与结构密度补召回。；PrecisionSurgeon: 收紧价值星评与正词表误伤，给推荐LF加负语境守卫并保留删除备选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 补盗窃粗俗陈旧等负词并加关键负语境守卫 |
| 新增 | `lf_neg_dirty_facility_pattern` | CoverageSynthesizer | 脏乱/设施故障强模式，瞄准negative高精度低覆盖子簇。 |
| 新增 | `lf_neg_contrast_tail_lb` | CoverageSynthesizer | 混合长评先扬后抑，对转折/尾段负极性加权，补negative遗漏。 |
| 新增 | `lf_neg_multi_complaint_density` | CoverageSynthesizer | 多重否定与投诉线索结构密度，瞄准多点投诉negative。 |
| 新增 | `lf_neg_food_amenity_lb` | CoverageSynthesizer | 餐饮/海滩/服务设施抱怨净极性，覆盖resort型negative。 |
