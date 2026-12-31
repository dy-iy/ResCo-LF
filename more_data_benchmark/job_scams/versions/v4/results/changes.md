# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补齐诈骗类（金钱承诺+申请漏斗+居家收入）覆盖，并用非诈骗职业领域与流程语篇平衡；PrecisionSurgeon: 收紧职员模糊岗误伤；外部投递式申请弃权；提高骗局平衡阈值并删低精度LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_scam_pitch_balance` | PrecisionSurgeon | 精度仅0.25且投票量极少，删去在候选评分中尝试更优 |
| 新增 | `lf_non_scam_prof_pipeline_balance` | CoverageSynthesizer | 正常类：职业流程/角色词丰富且无金钱诱骗词时判正常 |
| 新增 | `lf_scam_home_income_balance` | CoverageSynthesizer | 诈骗类：居家/自定时间+收益词，文本尾部CTA加权，扣减正规岗位词 |
