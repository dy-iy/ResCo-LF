# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差：i'm/just/个人叙述/疑问句；4条ham+1条spam付费性聊天。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_question_personal_nodigit` | CoverageSynthesizer | 带个人代词疑问句且无长号码/推广词投ham |
| 新增 | `lf_spam_adult_ring_cost` | CoverageSynthesizer | 性暗示+拨号/按分钟计费组合投spam |
| 新增 | `lf_ham_im_statement` | CoverageSynthesizer | 含I'm/I am的私人陈述且无长号码/引流词投ham |
| 新增 | `lf_ham_just_social` | CoverageSynthesizer | just+认知/社交动词且无硬垃圾线索投ham |
