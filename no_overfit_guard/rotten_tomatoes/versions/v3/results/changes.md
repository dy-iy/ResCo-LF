# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负面不足/转折与正面温情工艺簇；3负2正，pattern+结构+净极性。；PrecisionSurgeon: 限缩负向误伤、扩大正向否定窗口并补充通用负词；临界LF加删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_worth_seeing` | PrecisionSurgeon | 正向短语后出现通用负面词则弃权，防后段反转 |
| 修改 | `lf_lb_positive_praise_net` | PrecisionSurgeon | 扩大否定窗口并补充通用负词，加入条件句守卫 |
| 新增 | `lf_pat_pos_affect_craft` | CoverageSynthesizer | 正面 affect/craft 形容词邻近电影名词，或强推荐短语。 |
| 新增 | `lf_neg_deficit_explicit` | CoverageSynthesizer | 负面不足/缺陷显式短语，覆盖遗忘、过长、无进展、不配位。 |
| 新增 | `lf_struct_concessive_negative_tail` | CoverageSynthesizer | 转折/让步后尾句负面占优时判负，捕捉先扬后抑。 |
