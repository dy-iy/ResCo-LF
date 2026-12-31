# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 614 | 58 |
| LF 覆盖 | 2744 → 2869 | 301 → 314 |
| LF 新增 / 丢失覆盖 | 125 / 0 | 13 / 0 |
| 聚合输出 | 2729 → 2854 | 301 → 314 |
| 新增 / 丢失输出 | 125 / 0 | 13 / 0 |
| 预测变化样本 | 125 | 13 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 27 → 27 | 1 → 1 |
| 概率变化样本 | 125 | 13 |
| 最大概率差的均值 | 0.013673 | 0.013000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.60% | 62.20% |
| 全量 Macro-F1 | 81.52% | 83.08% |

验证集：修复 13 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_url_click_promo_spam | 59 | 6 |
| lf_first_person_activity_ham | 327 | 30 |
| lf_entity_placeholder_ham | 252 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ac960fb5130fd0fac21ca214b919092097b2a715476b8b043fb58b3d6ee2534c | a0560ad90cb1f1394621f756c845fdba54fb59d53d691ac2e668464e4c687bff |
| results/lf_votes.csv | 98c03de227c5f6d355e1c5491789fe34b79601a4b66b04db7b15024b6889c288 | f1ea1c787494d06658218a82cf7c310fb65a1fcecf5c6f0377898ba8dfa4fa06 |
| simple_vote/weak_labels.csv | 7fb16fc1ccd8bab08881b10d1fa843913c11d959f587f577312bd68c45501f1f | be19e0c3e3c7fa46b37919cf8540e7f1daa186d47a4cba77066da74b9d9f2146 |

</details>
