# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 重点补Negative残差：转折后负面、等待/收费摩擦、价值落差；Positive补员工清洁与食材质量。；PrecisionSurgeon: 三LF删除均掉分，改为加通用语义守卫收紧边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 加入否定、悔恨转折、局部负面与总体正面冲突守卫 |
| 修改 | `lf_neg_dismissal_pattern` | PrecisionSurgeon | 排除扣星误触、常来程度限定与10星误匹配 |
| 新增 | `lf_neg_value_mismatch_lexicon` | CoverageSynthesizer | 覆盖性价比落差与期望落空，补服务类外价值负面残差 |
| 新增 | `lf_neg_postbut_verdict_lexicon` | CoverageSynthesizer | 瞄准转折后及末段负面结论，加权净负面词典覆盖长评 |
| 新增 | `lf_pos_fresh_quality_lexicon` | MicroRepair | 收紧尾部否定/转折/反悔守卫，并微调正负分差阈值 |
