# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类召回：警示语、失望/乏味语篇净分；正类补罕见佳作与尾部净分；PrecisionSurgeon: 收紧正向推荐/表演赞美LF的否定与对比守卫，加严尾部净情感；推荐LF另附删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | PrecisionSurgeon | delete_delta_q>0，误伤集中且修复收益有限 |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 扩否定窗口，加禁租/禁看守卫与尾部净负面过滤 |
| 新增 | `lf_neg_lexicon_disappointment` | CoverageSynthesizer | 负类：失望落差语义词表，尾部与整体加权净负才投票 |
| 新增 | `lf_neg_lexicon_boring_craft` | CoverageSynthesizer | 负类：乏味/制作粗糙词表，尾部加权净负覆盖长评 |
| 新增 | `lf_pos_underrated_gem` | CoverageSynthesizer | 正类：被低估/小众佳作与力荐句式，覆盖正类残差簇 |
