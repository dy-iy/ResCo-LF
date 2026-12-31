# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 354 | 36 |
| LF 覆盖 | 939 → 1046 | 88 → 91 |
| LF 新增 / 丢失覆盖 | 107 / 0 | 3 / 0 |
| 聚合输出 | 939 → 1046 | 88 → 91 |
| 新增 / 丢失输出 | 107 / 0 | 3 / 0 |
| 预测变化样本 | 117 | 5 |
| 类别翻转 | 10 | 2 |
| 投票未变但聚合预测变化 | 6 | 2 |
| LF 冲突 | 5 → 10 | 2 → 2 |
| 概率变化样本 | 956 | 87 |
| 最大概率差的均值 | 0.050387 | 0.057076 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 71.67% | 72.50% |
| 全量 Macro-F1 | 82.81% | 82.54% |

验证集：修复 3 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_apology_emoticon_reaction | 26 | 3 |
| lf_spam_tracking_url_bare_link | 123 | 2 |
| lf_ham_positive_praise_balance | 217 | 32 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 903c39396387d049a94e6c20bc9d3e6cda275ea54e22ae49a4cc9fdb38ef8f7b | eeff4bfa51c4068adf327537ee925e3a2163305a386fa235b2c5ae3b22250119 |
| results/lf_votes.csv | 445ff76ecd6a5cc82c5dde102ebb3e3e5c85ae795a7d2534e4cf1b36fb4a791b | f2f8777c211a52a276ff8d8bf386d661cb26d34d51dddcb1bacc7efdae2c41b2 |
| Snorkel/weak_labels.csv | 0ec637db67829c68394bd35bfb3fca74cabf8cd8a314fdd49613cd714a678e73 | 2f23b2e23e90b470ef750c23c43738d2ff606087e99d65c713fc94958b162c7a |

</details>
