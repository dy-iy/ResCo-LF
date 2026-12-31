# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补漏class1的红药丸泛化、女性角色规训与全称贬损，class0的否定质疑与家庭中性语境。；PrecisionSurgeon: 删除低覆盖支持词LF；收紧URL与语用LF，补漏辱骂/暴力/网络黑话守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_not_sexist_supportive_lexicon` | PrecisionSurgeon | delete_delta_q为正且覆盖极低，词典与语用LF重叠 |
| 新增 | `lf_not_sexist_family_neutral_lexicon` | CoverageSynthesizer | 家庭/中性正向词净分且无辱称，覆盖class0日常语境 |
| 新增 | `lf_sexist_manosphere_lexicon` | CoverageSynthesizer | 红药丸/非自愿独身黑话短语，跨事件覆盖class1多子簇 |
| 新增 | `lf_not_sexist_denial_or_challenge` | CoverageSynthesizer | 否定仇恨女性、质疑反诉句式，覆盖class0争议子簇 |
| 新增 | `lf_sexist_universal_generalization` | CoverageSynthesizer | 女性全称泛化+贬损谓语，覆盖class1断言式性别歧视 |
