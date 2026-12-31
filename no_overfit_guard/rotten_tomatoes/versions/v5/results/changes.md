# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补足负面残差：淡化褒奖、否定式贬抑、刻薄浅薄；正面：感染力与条件式肯定。；PrecisionSurgeon: 删除低质负向LF；补正向词否定/比较守卫并扩充负面词

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_lb_pos_agreeable_net` | PrecisionSurgeon | 补正向词否定/比较守卫并扩充负面词 |
| 新增 | `lf_lb_negative_faint_praise` | CoverageSynthesizer | 负面簇1/2：淡化褒奖+转折否定，净负分 |
| 新增 | `lf_lb_negative_unpleasant_vapid` | CoverageSynthesizer | 负面簇0/1：刻薄浅薄词净负，排除否定反转 |
| 新增 | `lf_pat_pos_impact_craft_endorsement` | CoverageSynthesizer | 正面簇0/1/2：工艺完美、感染观众、superlative |
| 新增 | `lf_struct_neg_damning_faint_negation` | CoverageSynthesizer | 负面簇2：not too…、has its moments but、too busy to |
