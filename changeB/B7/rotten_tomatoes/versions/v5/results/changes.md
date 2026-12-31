# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负面残差簇2/0/1与正面簇0/1，采用淡化褒奖、贬斥模式、轻浅片长、工艺赞语、让步肯定五范式。；PrecisionSurgeon: 收紧词边界与否定/转折守卫，保留三个高价值LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_balance` | PrecisionSurgeon | 补problematic与短语扣分，加比较级/假设性语境守卫 |
| 新增 | `lf_pos_craft_story_balance` | CoverageSynthesizer | 正面簇0/1的工艺、故事与角色赞语，含尾段加权。 |
| 新增 | `lf_neg_faint_praise_balance` | CoverageSynthesizer | 瞄准负面簇2的淡薄褒奖与贬义褒词，兼顾净极性。 |
| 新增 | `lf_pos_concession_works_pattern` | CoverageSynthesizer | 正面簇1的让步转折后肯定与成片有效结构。 |
| 新增 | `lf_neg_thin_runtime_balance` | CoverageSynthesizer | 负面簇0/2的轻浅、冗长与乏力评语净分。 |
| 新增 | `lf_neg_dismissive_pattern` | CoverageSynthesizer | 负面簇1/2的贬斥比较、失败与否定结构。 |
