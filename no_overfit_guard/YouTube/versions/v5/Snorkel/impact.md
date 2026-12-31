# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 478 | 58 |
| LF 覆盖 | 990 → 1232 | 97 → 113 |
| LF 新增 / 丢失覆盖 | 242 / 0 | 16 / 0 |
| 聚合输出 | 990 → 1232 | 97 → 113 |
| 新增 / 丢失输出 | 242 / 0 | 16 / 0 |
| 预测变化样本 | 262 | 23 |
| 类别翻转 | 20 | 7 |
| 投票未变但聚合预测变化 | 12 | 3 |
| LF 冲突 | 18 → 24 | 1 → 1 |
| 概率变化样本 | 1154 | 109 |
| 最大概率差的均值 | 0.076442 | 0.074369 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 73.33% | 91.67% |
| 全量 Macro-F1 | 81.34% | 94.49% |

验证集：修复 22 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_benign_no_promo | 372 | 43 |
| lf_commercial_numeric_solicit | 94 | 11 |
| lf_obfuscated_or_spaced_url | 3 | 5 |
| lf_opinion_stance_no_promo | 10 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5bc43465cbe49d95c09275e09ca2e2d565b5a636ed279aed497cf6d6a217023d | 28de9b68d75b3af7035323890e2e75bd664d08215bfcee35c8711d48c5e9b347 |
| results/lf_votes.csv | 2fbaaf19e7c4095b9b63b245ed481eaeb97a562693ac4a5d2fd2c359547e8d5b | 6c3976a42f443b0a1810578af90723ead8c9f878100b44113afe595a84c4df2f |
| Snorkel/weak_labels.csv | 4cbbdba7fdff5f7e9d27f0fffb584a59c218859ef76336df4baffd21f7759a08 | 71a80053fcb5516cd9ed4d28fd325b8e752e949c51a47695d8e5e8819f0362fa |

</details>
