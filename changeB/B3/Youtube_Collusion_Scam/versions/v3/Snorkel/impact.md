# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 497 | 136 |
| LF 覆盖 | 551 → 785 | 176 → 229 |
| LF 新增 / 丢失覆盖 | 234 / 0 | 53 / 0 |
| 聚合输出 | 551 → 785 | 176 → 229 |
| 新增 / 丢失输出 | 234 / 0 | 53 / 0 |
| 预测变化样本 | 240 | 53 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 14 | 2 → 3 |
| 概率变化样本 | 594 | 167 |
| 最大概率差的均值 | 0.080731 | 0.076951 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.84% | 71.75% |
| 全量 Macro-F1 | 71.57% | 82.86% |

验证集：修复 49 · 退化 0 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_peer_dialogue_no_promo_structural | 276 | 73 |
| lf_trading_mentor_promo_balance | 224 | 61 |
| lf_value_debate_media_critique_lexicon | 14 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 04d1329fab2e6aa99044d4295324e5af90f9f6f0c11bb049ed40e16706b9d900 | b03f81284e9d98479e7835fa6cf31fcb1836b60c97a0f56d465668d905e84ec0 |
| results/lf_votes.csv | 054b425822b11bccb868744883d892195fd93040e3b0a1f1f7c9efbe9f619e6d | b215f016bcb07896f26d102478acb8dd94a6da36d4eab074729b591164261731 |
| Snorkel/weak_labels.csv | d47db6c7a4faff7a195f64909a8bd40d6e44a0d5af0697dc333204d5a00d3875 | 08e0c0bd7cd1d0f50ca4ea98da4d7b8009d3a8f275400471555dbdae8b8cfd66 |

</details>
