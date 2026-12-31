# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负面残差簇的贬损结论、低星评分与工艺批评，以及正面主观享受与邪典趣味，采用净极性平衡与精准模式互补。；PrecisionSurgeon: 收紧推荐类LF否定/条件守卫，删除弱LF，修复负向兜底词表边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | PrecisionSurgeon | delete_delta_q>0，删除立涨分 |
| 删除 | `lf_negative_recommendation` | PrecisionSurgeon | delete_delta_q微正，作为删除候补 |
| 新增 | `lf_neg_craft_criticism_balance` | CoverageSynthesizer | 负面工艺批评词表（表演/剧本/节奏），尾部加权净负极性覆盖中长评。 |
| 新增 | `lf_pos_subjective_enjoyment` | CoverageSynthesizer | 正面第一人称享受与推荐短语，尾部加权并抑制负面词，覆盖混合评。 |
| 新增 | `lf_neg_deflation_verdict` | CoverageSynthesizer | 瞄准负面残差：片尾贬损/未达预期/劝退短语，尾部加权并容忍少量褒词。 |
