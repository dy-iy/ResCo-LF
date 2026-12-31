# v2 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补足1类绝对概括、刻板印象、敌意威胁；0类中性问答与尊重讨论；PrecisionSurgeon: 收紧新闻中性LF的贬损守卫；收紧女性负面谓词的主谓边界；删除零贡献的性别角色LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_news_citation_neutral_0` | PrecisionSurgeon | 新闻/URL标记不可覆盖性别贬损语义，补充通用贬损谓词与打码辱骂守卫 |
| 新增 | `lf_new_neutral_question_0` | CoverageSynthesizer | 中性询问、澄清或讨论性别话题的问题句，无攻击词则判0 |
| 新增 | `lf_new_misogynist_hostility_1` | CoverageSynthesizer | 覆盖针对女性或女性称谓的驱逐、辱骂与暴力威胁结构 |
| 新增 | `lf_new_gender_stereotype_1` | CoverageSynthesizer | 覆盖典型女性刻板印象、软贬低与能力归因模式 |
| 新增 | `lf_new_women_generalization_1` | CoverageSynthesizer | 覆盖对女性全称贬低、物化与能力否定的性别歧视断言 |
