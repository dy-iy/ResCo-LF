# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准性暴力威胁、物化、刻板概括与中性约会/讨论残差；模式+语境计数。；PrecisionSurgeon: URL类LF补遮掩辱骂与泛化贬损守卫；emasculation移除空泛man up触发并加描述性语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补遮掩辱骂与贬损名词、'最差'句式及修饰窗口，收紧错误放行 |
| 修改 | `lf_new_url_neutral_no_slur` | PrecisionSurgeon | 补遮掩辱骂、贬损名词与更宽泛的贬损窗口，避免中性URL文本误判为0 |
| 修改 | `lf_new_emasculation_simile` | PrecisionSurgeon | 移除空泛man up/be a man触发，加seem/look like类描述语境守卫 |
| 新增 | `lf_new_violence_female_threat` | CoverageSynthesizer | 针对女性的暴力威胁、应得暴力；排除搭讪/发消息误命中。 |
| 新增 | `lf_new_dating_advice_neutral` | CoverageSynthesizer | 约会/搭讪建议结构且无辱称暴力，覆盖中性男性求助残差。 |
