# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类缺陷短评与否定质量、正类温暖人文及推荐结构，3负2正；PrecisionSurgeon: 三LF均保留修复：词表平衡加词形/连字符/否定窗，质量否定去误触发，观众吸引力加抑制守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_audience_appeal` | PrecisionSurgeon | 加弱化/假想/前文强贬义守卫，扩展受损类负评词 |
| 修改 | `lf_pos_lexicon_balance` | PrecisionSurgeon | 去连字符拆词误判，加词形与转折尾窗，堵住贬义支配 |
| 修改 | `lf_neg_quality_negation` | PrecisionSurgeon | nothing more than 加贬低例外与正面守卫，加克制好评守卫 |
| 新增 | `lf_new_neg_defect_lexicon` | CoverageSynthesizer | 负类：缺陷词净分与转折加权，覆盖中等长度负面 |
| 新增 | `lf_new_pos_warmth_lexicon` | CoverageSynthesizer | 正类：温暖人文情感词与转折加权，覆盖正残差 |
| 新增 | `lf_new_neg_short_verdict` | CoverageSynthesizer | 负类：直白差评短句与缺陷短语，覆盖残差短评 |
| 新增 | `lf_new_pos_recommend_pattern` | CoverageSynthesizer | 正类：推荐赞赏与正面输出结构，覆盖推荐倾向 |
