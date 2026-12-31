# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14096 | 1426 |
| LF 覆盖 | 49382 → 53055 | 5978 → 6367 |
| LF 新增 / 丢失覆盖 | 3673 / 0 | 389 / 0 |
| 聚合输出 | 47641 → 51327 | 5787 → 6192 |
| 新增 / 丢失输出 | 4210 / 524 | 458 / 53 |
| 预测变化样本 | 4773 | 522 |
| 类别翻转 | 39 | 11 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2804 → 3377 | 295 → 360 |
| 概率变化样本 | 5343 | 591 |
| 最大概率差的均值 | 0.033072 | 0.028486 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.98% | 47.03% |
| 全量 Macro-F1 | 59.20% | 62.07% |

验证集：修复 395 · 退化 29 · 新增误标 74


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
| simple_vote/metrics.json | bb0881c44ad91a54c86a44032af60915802540059e09e2cf5def3a3505e56687 | fc9abaf92cbe97fc7569746328adb44c194f07184cbffb509f37b1f6bcb38d62 |
| results/lf_votes.csv | 8e246a95053288dc9453734c664edca93d5addf92bbdff38767370bbf7e12530 | e9147db8a2ad5cc6e5aa0f9e7757a1e5bbe06ad64ae13b6bb42bd6f9744bfd2b |
| simple_vote/weak_labels.csv | 104b323d3ffdc66a30f2de4bb0fda7d03a3c6260e21a0e3712a012e51dfc1d5b | eb86dc1d926c8ded1ce63278f8a51b91918da34418c70635bf9e2efadc28b127 |

</details>
