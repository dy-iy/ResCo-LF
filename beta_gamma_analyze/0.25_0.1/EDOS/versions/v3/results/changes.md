# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 正类残差集中于概括贬损、性别辱称与物化暴力；0类需尊重支持与个人经历。3条正类pattern+2条0类lexicon/structural互补。；PrecisionSurgeon: 收紧URL与引用语境LF的误放行，删除零覆盖角色LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补全复数贬称与负面谓语，冲突时弃权 |
| 新增 | `lf_sexist_slur_targeted_gender` | CoverageSynthesizer | 针对女性或第二人称的性别辱称，排除批评或引用语境 |
| 新增 | `lf_sexist_women_derog_generalization` | CoverageSynthesizer | 女性概括贬损（shallow/objects/只想要等），带否定与引用护栏 |
| 新增 | `lf_not_sexist_personal_gender_stance` | CoverageSynthesizer | 第一人称女性经历或尊重女性立场，短回应式赞同 |
| 新增 | `lf_sexist_dehumanize_violence` | CoverageSynthesizer | 物化非人化或暴力威胁女性，含套索等表述，排除否定句 |
