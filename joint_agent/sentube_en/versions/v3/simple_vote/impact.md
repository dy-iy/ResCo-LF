# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1543 | 209 |
| LF 覆盖 | 4010 → 4259 | 487 → 521 |
| LF 新增 / 丢失覆盖 | 499 / 250 | 72 / 38 |
| 聚合输出 | 3992 → 4249 | 485 → 521 |
| 新增 / 丢失输出 | 515 / 258 | 74 / 38 |
| 预测变化样本 | 786 | 113 |
| 类别翻转 | 13 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 61 → 48 | 4 → 2 |
| 概率变化样本 | 827 | 114 |
| 最大概率差的均值 | 0.035560 | 0.035612 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.02% | 32.33% |
| 全量 Macro-F1 | 60.82% | 68.07% |

验证集：修复 75 · 退化 38 · 新增误标 0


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
| simple_vote/metrics.json | c8aa1c9af4b443ffb60a8446b44734ee43b4e6de211ee7ce8931233d3edb2ee2 | 580a7fa6cf03edd017282ab83c4a6daa5cffd6a55b21a26697435367d96a9428 |
| results/lf_votes.csv | 78640f9d620c6e4750ee7a7b3b07174e97ed942385b8ab6f133fa483ce0389a1 | c6cc2804dadbd697449c1c8494bd1358f37c669b588eac5e2aa0794f5c873144 |
| simple_vote/weak_labels.csv | bde43e50669a38aa3259323004220c3774cf31f56c9becd6151398dae70b0646 | 3c228bf8022b8355e0f078954bba5bb90177941de7b3594f1fed7e92c5824c7e |

</details>
