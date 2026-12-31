# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1346 | 142 |
| LF 覆盖 | 3340 → 3522 | 374 → 397 |
| LF 新增 / 丢失覆盖 | 182 / 0 | 23 / 0 |
| 聚合输出 | 3340 → 3522 | 374 → 397 |
| 新增 / 丢失输出 | 182 / 0 | 23 / 0 |
| 预测变化样本 | 183 | 24 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 38 → 48 | 2 → 5 |
| 概率变化样本 | 1673 | 204 |
| 最大概率差的均值 | 0.006594 | 0.010125 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.00% | 78.40% |
| 全量 Macro-F1 | 89.05% | 91.01% |

验证集：修复 23 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_adult_promo | 76 | 9 |
| lf_ham_relation_narrative | 1064 | 101 |
| lf_ya_affirm_ham | 193 | 27 |
| lf_ham_feel_vent | 113 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 59558d9395da74583aa176d4cba9fa14d155a0d2d1dc6d38e60f339d81fa5671 | c3de8273275cd631c3c98ad46f44b9b65142e62f74844351aac841290558a56a |
| results/lf_votes.csv | 685df0e81e2ddc519bb4f48837840454fcfddcabcb5ce03df402a372b89a022a | a69589397f802bb83b8e4abaead7e3337b4ebed1d81de48ba11074c37921d61c |
| Snorkel/weak_labels.csv | 289cc9e926008320b18a70697a77cba7e152fc5f5080366b38e47f3eb13c1dc6 | e248dd6cfcf178c84a06f4d732efd4bdff8da79ed0bf74dffa96e35b77a441d2 |

</details>
