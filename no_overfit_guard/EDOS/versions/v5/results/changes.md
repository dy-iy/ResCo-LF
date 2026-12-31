# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 残差子簇：class1群体概括贬损/物化占有/暴力辩护与刻板能力，class0关系问答与积极女性指称；含3条class1、2条class0，pattern与保护性词表。；PrecisionSurgeon: 三个LF边界收紧：敌意需直接指向女性，中性标记不覆盖贬损，谓词须直接修饰女性

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_news_citation_neutral_0` | PrecisionSurgeon | 中性标记前加贬损、排斥、石刑等硬线索，避免URL掩盖正类 |
| 新增 | `lf_add_sexual_objectification_1` | CoverageSynthesizer | class1：物化/占有框架、厨房服从、贬低性俚语与侮辱性称呼 |
| 新增 | `lf_add_gender_hostility_stereotype_1` | CoverageSynthesizer | class1：暴力/性侵合理化、能力刻板(false)与非辱称性别贬损 |
| 新增 | `lf_add_positive_female_mention_0` | MicroRepair | 强化复数侮辱词、女性概括句及性/贬损语境守卫，阳性仅在无负面线索时输出0。 |
| 新增 | `lf_add_group_neg_stereotype_1` | CoverageSynthesizer | class1：女性整体+负面概括断言，排除否定与正面修饰 |
