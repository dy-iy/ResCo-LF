# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1543 | 209 |
| LF 覆盖 | 4010 → 4259 | 487 → 521 |
| LF 新增 / 丢失覆盖 | 499 / 250 | 72 / 38 |
| 聚合输出 | 4010 → 4259 | 487 → 521 |
| 新增 / 丢失输出 | 499 / 250 | 72 / 38 |
| 预测变化样本 | 822 | 118 |
| 类别翻转 | 73 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 61 → 48 | 4 → 2 |
| 概率变化样本 | 1129 | 146 |
| 最大概率差的均值 | 0.007689 | 0.005957 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.03% | 31.46% |
| 全量 Macro-F1 | 31.06% | 49.28% |

验证集：修复 77 · 退化 38 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_casual_opinion | 409 | 62 |
| lf_free_device_domain_bait | 174 | 15 |
| lf_conversational_question | 479 | 76 |
| lf_interjection_banter | 469 | 72 |
| lf_product_comparison_opinion | 149 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d7b10e43ada7c11d9d22e810ceedd086c0e6d0c8bf84ccf4139edc95303b372d | e80131a7732f011b250a741bc4d42378c077bd9dc2baf27a96ed613bbf1b4901 |
| results/lf_votes.csv | 78640f9d620c6e4750ee7a7b3b07174e97ed942385b8ab6f133fa483ce0389a1 | c6cc2804dadbd697449c1c8494bd1358f37c669b588eac5e2aa0794f5c873144 |
| Snorkel/weak_labels.csv | 7b100bb5f9ee813aa989ed879126abb38df0a36e8cfdd8dbbe218b6a2608b374 | 560fe15de9541449cca03d80fe2445418502691022e2f33bf6d0902b366900b1 |

</details>
