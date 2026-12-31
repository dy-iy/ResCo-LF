# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负面残差：混合长评结尾、ok+价格、失望转折；正面：短评最高级与结尾加权词典；PrecisionSurgeon: 收紧四个LF边界：排除局部/条件否定、怀旧愿望框架、推荐替代项与误把局部/条件否定当整体；加权词典增加否定感知和强负向守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_end_lexicon` | CoverageSynthesizer | 正面cluster1/2：长评末段加权净正，含推荐与再来意愿 |
| 新增 | `lf_neg_decline_arc` | CoverageSynthesizer | 负面cluster0：明确失望、再也不来、想喜欢却失败或质量下滑 |
| 新增 | `lf_pos_short_superlative` | CoverageSynthesizer | 正面cluster0：短评无否定词且含best/love等最高级表达 |
| 新增 | `lf_neg_lukewarm_price` | CoverageSynthesizer | 负面cluster2：ok/average叠加没印象、性价比差或期望落空 |
| 新增 | `lf_neg_balanced_lexicon` | CoverageSynthesizer | 负面cluster1：混合长评末35%加权净负，压制前段好评 |
