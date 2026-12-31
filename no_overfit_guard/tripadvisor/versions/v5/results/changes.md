# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负面残差：混合长评净负值、性价比失望、卫生舒适、无解决与结论尾段，采用加权词表与模式。；PrecisionSurgeon: 收紧三个误伤 LF：否定阳性加否定词和距离守卫；房况 LF 加温和措辞与推荐语守卫；员工正评 LF 扩否定守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 高分LF但员工友好出现在失望/非四星等负语境；扩否定守卫 |
| 新增 | `lf_neg_hygiene_comfort_lexbal` | CoverageSynthesizer | 卫生与舒适硬伤多线索，抑制正向词干扰 |
| 新增 | `lf_neg_overall_verdict_tail_lexbal` | CoverageSynthesizer | 结论尾段整体负面判定，覆盖正开头负结尾 |
| 新增 | `lf_neg_no_resolution_pattern` | CoverageSynthesizer | 服务无道歉/退款/解决等强拒斥模式 |
| 新增 | `lf_neg_multiaspect_net_lexbal` | MicroRepair | 增加否定前缀排除、删中性词并提高阈值 |
