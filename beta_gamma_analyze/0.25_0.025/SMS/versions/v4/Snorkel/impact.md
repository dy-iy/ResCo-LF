# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 882 | 105 |
| LF 覆盖 | 3159 → 3340 | 343 → 374 |
| LF 新增 / 丢失覆盖 | 181 / 0 | 31 / 0 |
| 聚合输出 | 3159 → 3340 | 343 → 374 |
| 新增 / 丢失输出 | 181 / 0 | 31 / 0 |
| 预测变化样本 | 185 | 31 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 33 → 38 | 2 → 2 |
| 概率变化样本 | 1011 | 128 |
| 最大概率差的均值 | 0.007730 | 0.013337 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.80% | 74.00% |
| 全量 Macro-F1 | 85.11% | 89.05% |

验证集：修复 31 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_informal_chat_ham | 501 | 61 |
| lf_premium_rate_spam | 62 | 7 |
| lf_ask_remember_ham | 87 | 13 |
| lf_lucky_url_spam | 64 | 8 |
| lf_apology_hope_ham | 227 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 137cf5a30e0e7602a3fdfc6f184fa6b396e8b91c6a910bef8674e6107bbbd3d1 | 59558d9395da74583aa176d4cba9fa14d155a0d2d1dc6d38e60f339d81fa5671 |
| results/lf_votes.csv | c43ffa50c14c00cd61f8e3bc2f40af3b79827d5b592a2d0c5c12bc29b319d4fe | 685df0e81e2ddc519bb4f48837840454fcfddcabcb5ce03df402a372b89a022a |
| Snorkel/weak_labels.csv | 40ae99dbf56ba7d58ec41023ac41f880d71a7dfbcaf2921ae8bfcb661773887c | 289cc9e926008320b18a70697a77cba7e152fc5f5080366b38e47f3eb13c1dc6 |

</details>
