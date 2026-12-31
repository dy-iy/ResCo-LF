# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类工艺缺陷、拒推、时长句与正类温和认可、易看乐趣线索，词典+模式互补；PrecisionSurgeon: 收紧否定与转折边界，删除低精度泛词LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_lb_negative_pan_net` | PrecisionSurgeon | 扩展not/n't否定窗口，补diverting/good/warmth等正向词 |
| 新增 | `lf_lb_pos_agreeable_net` | CoverageSynthesizer | 正类温和赞许簇：轻中度褒义词净分，转折后加权 |
| 新增 | `lf_lb_neg_craft_deficit` | CoverageSynthesizer | 负类工艺缺陷簇：负面制作词净分高于褒义词即投负 |
| 新增 | `lf_pat_neg_no_endorsement` | CoverageSynthesizer | 负类拒绝推荐或缺陷句：不值、别去、从不奏效、失败 |
| 新增 | `lf_pat_pos_mild_endorsement` | CoverageSynthesizer | 正类温和认可句：易看、乐享、奏效、不失望、值得一看 |
