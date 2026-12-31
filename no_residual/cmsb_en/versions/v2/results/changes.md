# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 3条性歧视(群体贬损/角色规范/贬低女性运动)+2条非性歧视(节日起敬/赞扬尊重)，正则配语义守卫；PrecisionSurgeon: 收紧否认-转折型性别歧视LF至群体性指称，排除特定个体与性别陈述语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_nonsexist_praise_respect` | CoverageSynthesizer | 瞄准0类：赞扬女性品质、表达尊重感谢或性别平等支持。 |
| 新增 | `lf_nonsexist_womens_day` | CoverageSynthesizer | 瞄准0类：妇女节/无女性日等节日祝福与致敬表达。 |
| 新增 | `lf_sexist_group_neg` | CoverageSynthesizer | 瞄准1类：对女性群体的负面概括或贬低能力的表述。 |
| 新增 | `lf_sexist_prescriptive_role` | CoverageSynthesizer | 瞄准1类：规定女性应/不应做什么及性别分工角色话语。 |
| 新增 | `lf_sexist_dismiss_women_activity` | CoverageSynthesizer | 瞄准1类：贬低女性体育运动或女性从业者能力的比较/否定句。 |
