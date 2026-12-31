# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对性别刻板概括、物化辱骂、暴力威胁与中立性别疑问/反歧视讨论补充候选；PrecisionSurgeon: 收紧URL类LF：补复数辱称与贬损共现守卫；扩充性别角色模式；删除零覆盖平权LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补复数辱称、贬损词与女性指称的邻近共现，并覆盖“忽视女性”等排斥性措辞 |
| 新增 | `lf_sexist_generalization_stereotype` | CoverageSynthesizer | 女性群体加负面概括或刻板框架，排除否定 |
| 新增 | `lf_sexist_misogynist_threat` | CoverageSynthesizer | 女性称谓与暴力威胁近距离共现 |
