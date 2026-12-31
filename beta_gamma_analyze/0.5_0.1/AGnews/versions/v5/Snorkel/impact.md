# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14096 | 1426 |
| LF 覆盖 | 49382 → 53055 | 5978 → 6367 |
| LF 新增 / 丢失覆盖 | 3673 / 0 | 389 / 0 |
| 聚合输出 | 49382 → 53055 | 5978 → 6367 |
| 新增 / 丢失输出 | 3673 / 0 | 389 / 0 |
| 预测变化样本 | 5012 | 539 |
| 类别翻转 | 1339 | 150 |
| 投票未变但聚合预测变化 | 507 | 49 |
| LF 冲突 | 2804 → 3377 | 295 → 360 |
| 概率变化样本 | 51804 | 6203 |
| 最大概率差的均值 | 0.073406 | 0.064886 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.88% | 47.63% |
| 全量 Macro-F1 | 59.82% | 62.29% |

验证集：修复 411 · 退化 81 · 新增误标 127


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_biz_corporate_finance_lexicon | 6513 | 665 |
| lf_world_international_politics_lexicon | 3983 | 392 |
| lf_tech_space_research_lexicon | 1530 | 142 |
| lf_biz_financial_metric_pattern | 3327 | 320 |
| lf_biz_macro_fiscal_lexicon | 325 | 48 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b799aeca764695c4dcc0411216aaad8bd4671f072cb4daa327a30539fcbe05d6 | 1f6ffcafc1a80b5924492a29c4d6dfba9be7bebe470a4576eb9272216aa790d9 |
| results/lf_votes.csv | 8e246a95053288dc9453734c664edca93d5addf92bbdff38767370bbf7e12530 | e9147db8a2ad5cc6e5aa0f9e7757a1e5bbe06ad64ae13b6bb42bd6f9744bfd2b |
| Snorkel/weak_labels.csv | 2153aba89c8bce919e30da47db2cb35cecbeb77ff8bf82605bca5458bbf3d29d | f0e42650ff19d31e1802df3f456c1a15caf749a6817d8a4caa2697783f6440ff |

</details>
