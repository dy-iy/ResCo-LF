# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖女性泛化贬损、去人性化、厌女命令、二称辱击及中性讨论残差；PrecisionSurgeon: 收紧新闻中性LF的性别贬损守卫；修正女性负面谓词误触；删除零覆盖角色LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_news_citation_neutral_0` | PrecisionSurgeon | 增加女性负面谓词与贬损性占有词守卫，避免中性词把性别贬损判0 |
| 新增 | `lf_new_neutral_discourse_0` | CoverageSynthesizer | 类0：中性高精度信号词共现且无辱称/物化/敌意 |
| 新增 | `lf_new_dehumanize_objectify_1` | CoverageSynthesizer | 类1：物化、生育工具、性物件及猫粮类去人性化 |
| 新增 | `lf_new_gendered_target_insult_1` | CoverageSynthesizer | 类1：二称女性辱骂式称呼、闭嘴驱逐与「typical woman」 |
