# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 负类召回落后：主攻0类(净极性/设施故障/否决语)，1类补充净极性与面向赞誉；PrecisionSurgeon: 三LF删除均掉分不删，全部收紧边界：排除正向习语、跨主体误判与否定推荐

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_lexicon_balance_net` | CoverageSynthesizer | 1类：尾段加权净正极性，负线索少且净分领先 |
| 新增 | `lf_pos_aspect_praise` | CoverageSynthesizer | 1类：位置/员工/房间/餐饮/性价比多面向正面；无严重负面词 |
| 新增 | `lf_neg_lexicon_balance_net` | CoverageSynthesizer | 0类：转折/尾段加权净负极性，需多条负线索 |
| 新增 | `lf_neg_facility_failure_pattern` | CoverageSynthesizer | 0类：房间/设施故障与卫生缺陷(异味、破损、不工作) |
| 新增 | `lf_neg_verdict_severe` | CoverageSynthesizer | 0类：强否决语(不再来/别住)叠加严重负面描述 |
