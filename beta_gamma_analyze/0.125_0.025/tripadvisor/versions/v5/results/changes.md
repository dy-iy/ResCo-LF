# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面残差中的混合好评、卫生缺陷、性价比失望与服务态度，采用加权净极性+邻近正则，兼顾正向位置舒适线索。；PrecisionSurgeon: 外科修复3个问题LF：收紧期望缺口、正词典负面护栏、睡眠噪音广触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_expectation_gap_pattern` | PrecisionSurgeon | 移除宽泛not worth/星级匹配，增加整体正面与局部否定守卫 |
| 新增 | `lf_neg_value_letdown_pattern` | CoverageSynthesizer | 覆盖性价比失望与低于预期表达，瞄准先好评后贬值的负面残差。 |
