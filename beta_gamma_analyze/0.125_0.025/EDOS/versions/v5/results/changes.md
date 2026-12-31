# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准1类能力贬低/普遍负面刻板/红丸交易框架子簇，以及0类第一人称否定与中性双性别共现；PrecisionSurgeon: 三LF删除均掉分，全部改为收紧边界：限制脏话无性别针对才投0，补遮蔽辱骂词与否定式泛化，泛化谓词要求系词连接并加从句/否定守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补星号遮蔽辱骂、贬称词及不信任女性类泛化否定触发 |
| 修改 | `lf_new_not_sexist_general_profanity_no_slur` | PrecisionSurgeon | 补女性贬称与脏话近距/归因语境守卫，避免女性攻击被投0 |
| 新增 | `lf_new_sexist_manosphere_transactional` | CoverageSynthesizer | 1类：红丸、查德、围绕者等交易框架词，含女性指向即判 |
| 新增 | `lf_new_sexist_universal_negative_stereotype` | CoverageSynthesizer | 1类：全称量化加负面刻板谓语，跨事件泛化 |
| 新增 | `lf_new_not_sexist_first_person_negation` | CoverageSynthesizer | 0类：第一人称否定或自我区分句式，排除辱称与贬低 |
