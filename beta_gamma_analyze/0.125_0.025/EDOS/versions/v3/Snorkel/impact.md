# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 470 | 76 |
| LF 覆盖 | 1692 → 1978 | 259 → 289 |
| LF 新增 / 丢失覆盖 | 332 / 46 | 46 / 16 |
| 聚合输出 | 1692 → 1978 | 259 → 289 |
| 新增 / 丢失输出 | 332 / 46 | 46 / 16 |
| 预测变化样本 | 435 | 71 |
| 类别翻转 | 57 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 14 | 1 → 1 |
| 概率变化样本 | 2006 | 304 |
| 最大概率差的均值 | 0.005717 | 0.006909 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 11.45% |
| 全量 Macro-F1 | 12.05% | 14.96% |

验证集：修复 38 · 退化 9 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 46 | 15 |
| lf_not_sexist_citation_context | 9 | 4 |
| lf_sexist_generalized_negative_predicate | 174 | 27 |
| lf_not_sexist_advice_reply | 238 | 28 |
| lf_sexist_stereotype_generalization | 15 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | 41cec30e8a98da3ef1b54dd61505cc09923eab19543ae4a1acc631980456e53b |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 48f5807387b384e4d005ca13debc9f036ddf1e53795d4d7d49d6a1e4426cdaab |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | 7ff6471bb2c5c143d77ba46b09c823eaa780eb3a10949d19cd98eb78792d06a8 |

</details>
