# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1492 | 152 |
| LF 覆盖 | 2348 → 2931 | 255 → 321 |
| LF 新增 / 丢失覆盖 | 583 / 0 | 66 / 0 |
| 聚合输出 | 2334 → 2891 | 252 → 317 |
| 新增 / 丢失输出 | 575 / 18 | 65 / 0 |
| 预测变化样本 | 593 | 65 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 66 | 3 → 8 |
| 概率变化样本 | 615 | 69 |
| 最大概率差的均值 | 0.066003 | 0.067667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.60% | 62.40% |
| 全量 Macro-F1 | 70.72% | 82.10% |

验证集：修复 64 · 退化 0 · 新增误标 1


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
| simple_vote/metrics.json | 666749e7cf566d5ec375f24328c98588ab2da01cbce46a8644f9e8eb744ae8e6 | b9b9ce2e888c166d29317ee7138645c457dc77a2a720dd4fb6f80a3ca3eec8f8 |
| results/lf_votes.csv | 602cb6e143e03255aa3f9cb5dd47df00cc379c81329e014c6eb08736c6241afa | 111b3e4d00301b01788f915a6586e17bd48f60368b443bd02d6b776aad89c817 |
| simple_vote/weak_labels.csv | 60466cbac9c64a6ce89c429bf662a6bc30c9bd035730042bab5d579efe7b54ec | ca058545b3440944665191c881a08e04b439633ef9db5468b395685608890a8c |

</details>
