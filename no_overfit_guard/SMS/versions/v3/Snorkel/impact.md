# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1492 | 152 |
| LF 覆盖 | 2348 → 2931 | 255 → 321 |
| LF 新增 / 丢失覆盖 | 583 / 0 | 66 / 0 |
| 聚合输出 | 2348 → 2931 | 255 → 321 |
| 新增 / 丢失输出 | 583 / 0 | 66 / 0 |
| 预测变化样本 | 588 | 66 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 14 → 66 | 3 → 8 |
| 概率变化样本 | 1737 | 186 |
| 最大概率差的均值 | 0.043440 | 0.047562 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.20% | 63.20% |
| 全量 Macro-F1 | 71.04% | 82.81% |

验证集：修复 65 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_long_numeric_call | 429 | 46 |
| lf_ham_casual_short | 534 | 55 |
| lf_spam_account_billing | 60 | 9 |
| lf_ham_chat_markers | 493 | 49 |
| lf_ham_everyday_activity | 210 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6751b0c8f904994368504d02fc8d6be0d621d822694ce69d862db2053f1efc62 | 5cd6c8c5f99791857e33ab4a60833332488ed7e1fccbbc9c1ed82fee1a1783d9 |
| results/lf_votes.csv | 602cb6e143e03255aa3f9cb5dd47df00cc379c81329e014c6eb08736c6241afa | 111b3e4d00301b01788f915a6586e17bd48f60368b443bd02d6b776aad89c817 |
| Snorkel/weak_labels.csv | efbb9012d2efd98be060bf5abdd8568e94f9b796058bf69f4bd927a1e4698f77 | 8f874152198749a68f5c3fc0adc4e4470b3d48b776eb710b84002592aef2bbac |

</details>
