# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 覆盖女性贬损泛化、辱称短语，以及无辱称粗口/分析/政治话语的非歧视类。；PrecisionSurgeon: 三个LF删分均为负故保留；收紧URL、泛化谓词、建议回复边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_new_sexist_female_slur_phrase` | CoverageSynthesizer | 补充女性辱称短语/呼语变体，瞄准class1侮辱簇。 |
| 新增 | `lf_new_not_sexist_general_profanity_no_slur` | CoverageSynthesizer | 无性别辱称的泛骂/粗口判为非歧视，瞄准class0。 |
| 新增 | `lf_new_not_sexist_political_hashtag_discourse` | CoverageSynthesizer | 政治标签/用户提及推文无性别辱称判0，瞄准class0。 |
| 新增 | `lf_new_sexist_demeaning_womanhood` | CoverageSynthesizer | 瞄准女性贬损泛化与本质化比较，覆盖class1残差。 |
