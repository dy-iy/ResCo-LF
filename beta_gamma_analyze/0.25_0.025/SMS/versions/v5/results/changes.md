# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 主攻ham未覆盖：ya/oh短应答、情绪宣泄、时间日常叙事与关系叙述；辅以成人/铃声引流spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_adult_promo` | CoverageSynthesizer | 成人/铃声词叠加@、reply、免费下载等动作判spam |
| 新增 | `lf_ham_relation_narrative` | CoverageSynthesizer | 第一人称+他人关系词+多分句且无促销判ham |
| 新增 | `lf_ya_affirm_ham` | CoverageSynthesizer | 短应答ya/oh/well开头，无链接数字促销，判ham |
| 新增 | `lf_ham_feel_vent` | CoverageSynthesizer | 个人情绪词如feel/wish/alone累计且无促销判ham |
