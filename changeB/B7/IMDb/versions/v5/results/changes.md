# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类想喜欢却失望/出戏无聊/平庸淡贬，正类粉丝条件推荐与重看怀旧，主攻长文语篇净极性。；PrecisionSurgeon: 修复转折结论、弱者反驳与质量尾部三处边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_contrast_conclusion` | PrecisionSurgeon | 限定最后转折后结论，补否定与bad guys守卫。 |
| 修改 | `lf_pos_underdog_rebuttal` | PrecisionSurgeon | 增强负向兜底并需正向锚点，拦住反例。 |
| 新增 | `lf_neg_faint_praise_lex` | CoverageSynthesizer | 负类：平庸、一般、不值一提等淡贬词，用强赞词做抑制并尾段加权。 |
| 新增 | `lf_neg_disengagement_lex` | CoverageSynthesizer | 负类：出戏、无聊、快进关掉等投入失败信号，带否定免疫与尾段加权。 |
| 新增 | `lf_pos_nostalgia_rewatch` | CoverageSynthesizer | 正类：重看、怀旧、最爱与经久不衰线索叠加净极性。 |
| 新增 | `lf_neg_wanted_to_like` | CoverageSynthesizer | 负类：想看却失望的期待落差加否定评价，覆盖长评中后段。 |
| 新增 | `lf_pos_fan_conditional` | CoverageSynthesizer | 正类：面向粉丝或类型爱好者的条件推荐、值得一看及推荐语。 |
