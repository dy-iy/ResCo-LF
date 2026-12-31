# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 3条攻诈骗类（公司简介样板、斜杠堆标题+拼写错、低特异文员套话），2条攻正常类（资历结构化、团队/客户运营语篇）；PrecisionSurgeon: 对职责LF与闲暇赚钱LF各给出收紧守卫的modify及delete备选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_team_responsibilities` | PrecisionSurgeon | 加诈骗话术守卫，避免将职责模板误判为正常职位 |
| 新增 | `lf_scam_corp_overview_lex` | CoverageSynthesizer | 1:scam；开头公司简介样板词组加权计分，扣除资历要求词 |
| 新增 | `lf_scam_clerical_generic_lex` | CoverageSynthesizer | 1:scam；接电话/归档等低特异套话多而资历要求词少 |
| 新增 | `lf_non_scam_team_culture_lex` | CoverageSynthesizer | 0:non-scam；团队/产品/客户运营文化词覆盖残差簇 |
| 新增 | `lf_scam_slash_title_typo` | CoverageSynthesizer | 1:scam；多重斜杠堆砌职位名、常见拼写错误、急需+全职兼职 |
