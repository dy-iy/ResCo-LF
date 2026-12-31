# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负面残差优先：否定式落空、劝退/无新意模式3条；正面娱乐词净分与普适推荐2条；PrecisionSurgeon: 三条LF删掉均掉分，统一改为补否定/转折守卫，收紧触发，不删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_audience_appeal` | PrecisionSurgeon | 增加弱化程度副词、其后出现贬义词时的排除规则，避免被 mild/though/stymied 误判 |
| 修改 | `lf_pos_lexicon_balance` | PrecisionSurgeon | 原版把否定词后的褒义词算作正面，现改为按分句计算并识别否定；补充通用负面词 |
| 新增 | `lf_neg_no_fresh_idea` | CoverageSynthesizer | 负面：无新意想法、问题在于、套路化流水线 |
| 新增 | `lf_pos_universal_endorsement` | CoverageSynthesizer | 正面：必看、家庭皆宜、全民可享用的推荐句型 |
