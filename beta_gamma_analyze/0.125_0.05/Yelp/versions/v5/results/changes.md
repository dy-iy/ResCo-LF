# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面残差簇：失望混合、投诉叙事、替代建议与服务冲突；含1条正面回归。；PrecisionSurgeon: 收紧正向词典尾部守卫（否定/告别式结尾弃权）；修正dismissal误触发边界并回退正向成语。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 增加否定/不复返守卫与尾部正向需占优，避免褒中带终局差评误判 |
| 修改 | `lf_pos_lexicon_discourse` | PrecisionSurgeon | 扩否定窗口，加重否定/贬低/优劣对比副标题惩罚并提高阈值 |
| 新增 | `lf_neg_recount_failure_structure` | CoverageSynthesizer | 负面：第一人称复述“被告知/询问/等待”与失败结果叠加的服务事故。 |
| 新增 | `lf_neg_disappointed_expectation_balance` | CoverageSynthesizer | 负面：覆盖“想喜欢却失望/平庸混合”长评论，尾部加权净负。 |
| 新增 | `lf_neg_comparative_go_elsewhere` | CoverageSynthesizer | 负面：比较贬低与“不如去别家/省点钱”替代建议模式。 |
