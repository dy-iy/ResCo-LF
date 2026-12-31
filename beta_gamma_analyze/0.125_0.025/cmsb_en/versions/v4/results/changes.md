# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准性别贬损/刻板与MKR中立语境，新增5条互补规则；PrecisionSurgeon: 收紧否认句式至群体泛化目标，排除单一个体案例误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_nonsexist_mkr_context` | CoverageSynthesizer | MKR/My Kitchen Rules语境且无辱骂或群体贬低时判非性别歧视 |
| 新增 | `lf_sexist_apology_dismissal` | CoverageSynthesizer | 道歉/免责声明+性别群体+贬损词组合，识别伪中立性别贬损 |
| 新增 | `lf_nonsexist_meta_sexism_reject` | CoverageSynthesizer | 明确反对性别歧视、平等对待或谴责sexist时判非歧视 |
| 新增 | `lf_sexist_negative_trait_generalization` | CoverageSynthesizer | 女性群体+负面特质词共现，覆盖刻板印象泛化贬损 |
