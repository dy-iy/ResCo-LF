# v3 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 残差负面瞄准混合/失望/剧情表演失败，正面向赞美与推荐；3条词汇平衡+2条精准模式。；PrecisionSurgeon: 收紧三个正类LF：增加否定/转折/归属守卫与强负判结尾拦截，抑制误报

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 扩否定窗口，加背景专属词扣权与整段/尾段强负判守卫 |
| 新增 | `lf_neg_mixed_tail_net` | CoverageSynthesizer | 负面长文净极性：尾部加权并覆盖口语化否定短语 |
| 新增 | `lf_pos_praise_tail_net` | CoverageSynthesizer | 正面赞美净极性：奖励尾段强褒义词，抑制否定 |
| 新增 | `lf_neg_plot_script_fail` | CoverageSynthesizer | 针对剧情/表演/剧本失败组合，覆盖负面残差簇 |
| 新增 | `lf_neg_contrast_disappoint_net` | CoverageSynthesizer | 负面混合期待落差：转折词+失望线索+尾段负分 |
