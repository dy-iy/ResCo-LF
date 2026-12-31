# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补充性别歧视类残差：群体贬损、暴力威胁、非人化描述；并覆盖非歧视性别讨论与URL中性语境。；PrecisionSurgeon: URL语境LF收紧侮辱/贬损门控，引用LF限定研究句式，删除零覆盖角色LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | MicroRepair | 新增全局贬损词、概括否定与惊叹式女性指称守卫，模糊时弃权。 |
| 新增 | `lf_sexist_generalized_women_contempt` | CoverageSynthesizer | 瞄准class1群体贬损与刻板概括，女性群体主语接负面谓语。 |
| 新增 | `lf_sexist_violent_threat_female` | CoverageSynthesizer | 瞄准class1暴力威胁女性表达，如绞索、杀害、殴打、十字架等。 |
| 新增 | `lf_sexist_dehumanizing_description` | CoverageSynthesizer | 瞄准class1非人化与极度蔑视描述，如空壳、悲惨存在、繁殖机器等。 |
| 新增 | `lf_not_sexist_gender_discussion` | CoverageSynthesizer | 瞄准class0性别议题分析讨论与针对男性的泛化陈述，排除辱称与贬女模式。 |
