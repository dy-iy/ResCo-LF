# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 补足性别歧视行为限制与人身负面评价，并以引语归属和日常语境覆盖非歧视残差。；PrecisionSurgeon: 三个LF均因删掉掉分且误伤明确，全部做边界收紧的modify；不提议delete。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_new_sexist_women_capability_restriction` | CoverageSynthesizer | 覆盖女性能力/行为被否定与限制的性别歧视表达 |
| 新增 | `lf_new_nonsexist_casual_gender_commentary` | CoverageSynthesizer | 覆盖含性别词且带多个日常口语线索、无歧视标记的评论 |
| 新增 | `lf_new_sexist_men_role_restriction` | CoverageSynthesizer | 覆盖要求男性不得从事某行为或仅限男性的角色限制 |
