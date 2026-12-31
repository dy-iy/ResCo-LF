# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1484 | 170 |
| LF 覆盖 | 2794 → 3170 | 318 → 362 |
| LF 新增 / 丢失覆盖 | 376 / 0 | 44 / 0 |
| 聚合输出 | 2794 → 3170 | 318 → 362 |
| 新增 / 丢失输出 | 376 / 0 | 44 / 0 |
| 预测变化样本 | 376 | 44 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 41 → 41 | 2 → 2 |
| 概率变化样本 | 2046 | 242 |
| 最大概率差的均值 | 0.022852 | 0.026417 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.20% | 72.00% |
| 全量 Macro-F1 | 85.27% | 89.37% |

验证集：修复 44 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_informal_banter | 480 | 65 |
| lf_ham_first_person_narrative | 888 | 95 |
| lf_spam_urgent_cash_offer | 155 | 20 |
| lf_ham_wellbeing_wish | 170 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 22c820fff41987a27d5b59e82020fae30ec19acb31fce44787ab7a9841844a8c | dbaa4f817172d473bffb4f993cc99d7822be3ce1a80eddff1fdb1d1204d84ece |
| results/lf_votes.csv | 1b8cccd26a423f66a635769f60b2165085e918731304149b50c2bea0fd90d17f | 90889448a8dbffd2622055e627a01070c7140b978dab80187fbe74c0c166f954 |
| Snorkel/weak_labels.csv | 5bed9d614bad219e6dab8949b5f1c3b64824a5107aee805bebfdc938f39526b1 | c48b7e798e10a7c1d9ef138c3e07c753aac2335a36b9772239dc376d38bf176f |

</details>
