# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面残差簇：尾部加权净极性、强负面短语、工艺批评正则；正面补强欣赏词与推荐模式。；PrecisionSurgeon: 否定/转折语境守卫收紧，正负词典边界修复，全部保留

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_phrase_lexicon` | PrecisionSurgeon | 短语优先计分，加否定窗、第二人称love it、通用负短语排除 |
| 修改 | `lf_neg_diminish_phrase_lex` | PrecisionSurgeon | never fails to/with nothing more than 等表述豁免，好片加轻度贬低弃权 |
| 新增 | `lf_pos_appreciation_tail_lexicon` | CoverageSynthesizer | 正面残差：欣赏词尾部加权，含否定词规避 |
| 新增 | `lf_neg_tail_net_lexicon` | CoverageSynthesizer | 负面残差：后段加权净极性，覆盖长评整体贬义 |
| 新增 | `lf_neg_craft_complaint_pattern` | CoverageSynthesizer | 负面残差：剧本、表演、节奏等工艺批评模式 |
| 新增 | `lf_pos_strong_recommend_pattern` | CoverageSynthesizer | 正面残差：强推荐与成片质量短语，带否定规避 |
| 新增 | `lf_neg_strong_critique_phrases` | CoverageSynthesizer | 负面残差：强否定短语与多重弱否定组合 |
