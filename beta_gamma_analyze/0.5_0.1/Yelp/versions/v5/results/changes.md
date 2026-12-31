# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负面残差：服务态度/等待、菜品口味缺陷、由好变差、长文净负面及转折后负面收尾，采用词典平衡与结构模式互补。；PrecisionSurgeon: 收紧三个正向LF的强负面语境守卫，并对服务/产品LF保留删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_mild_caveat_net` | PrecisionSurgeon | 补充underwhelmed/not a fan等强负面守卫，收紧短评论放行 |
| 新增 | `lf_neg_food_taste_defect` | CoverageSynthesizer | 覆盖食物口味缺陷：没味道、过咸油腻、无法入口、口感差 |
| 新增 | `lf_neg_past_great_downhill` | CoverageSynthesizer | 覆盖过去好如今差，服务/质量下滑，兼顾但/然而后负面 |
| 新增 | `lf_neg_contrast_tail_turn` | CoverageSynthesizer | 捕捉先扬后抑：但/然而/不幸后段负面占优，覆盖服务与食物收尾差评 |
| 新增 | `lf_neg_longtext_net_verdict` | CoverageSynthesizer | 长文负面净极性：多负面线索且尾段负面加权，互补正负混合 |
