# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮覆盖1类女性负面泛化、暴力威胁与物化，并用反男或支持女性及约会建议补0类。；PrecisionSurgeon: 威胁仅留祈使/道义式并加新闻守卫；URL负类补上性别歧视守卫；刻板印象收紧为主语紧邻

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 在判定0前补上针对性否定、性化、他者化、性贬损等歧视守卫，避免漏掉真阳性 |
| 新增 | `lf_nonsexist_dating_advice` | MicroRepair | 收紧建议短语并加入性物化、侮辱与操纵性关注守卫 |
| 新增 | `lf_sexist_violence_threat_to_women` | CoverageSynthesizer | 覆盖1类：对女性暴力、死亡与绳索等威胁表达。 |
