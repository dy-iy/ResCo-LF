# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2035 | 263 |
| LF 覆盖 | 6190 → 6766 | 846 → 923 |
| LF 新增 / 丢失覆盖 | 582 / 6 | 80 / 3 |
| 聚合输出 | 6190 → 6766 | 846 → 923 |
| 新增 / 丢失输出 | 582 / 6 | 80 / 3 |
| 预测变化样本 | 595 | 83 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 25 → 26 | 1 → 0 |
| 概率变化样本 | 2330 | 342 |
| 最大概率差的均值 | 0.001855 | 0.001639 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 51.50% | 56.30% |
| 全量 Macro-F1 | 51.90% | 53.95% |

验证集：修复 80 · 退化 3 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_google_search_pitch | 22 | 4 |
| lf_experience_ownership_statement | 1057 | 121 |
| lf_agreement_endorsement_reply | 591 | 88 |
| lf_spec_comparison_discussion | 314 | 53 |
| lf_reasoned_verdict_lexicon | 310 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f1235d3bc66fbadd70d2a48953a424c41851f9f430177619b4845720ca1acfd7 | 64b294cad398e23475db8f2396dce7c01ed384d8e5b6c46382d038381d8ce05e |
| results/lf_votes.csv | 4931b0371c0bf35fc7a8fbb9abe0fcdcb6e1a19fa01e156cd9b59f55e0a31cf3 | a278b9ba843ff1c2304ccff26727b02b936a12797070864a7a150700ce353fc2 |
| Snorkel/weak_labels.csv | 73f718c2f5191450d1e696b2cd8a73c8050d724996dc55169cc251995f8de568 | bc72ea29877a54ca13db2b697b8ad0ff140268a5225b27c9610026c9fd4b304b |

</details>
