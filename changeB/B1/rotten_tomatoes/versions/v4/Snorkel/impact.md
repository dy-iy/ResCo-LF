# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 766 | 91 |
| LF 覆盖 | 2322 → 2550 | 270 → 298 |
| LF 新增 / 丢失覆盖 | 228 / 0 | 28 / 0 |
| 聚合输出 | 2322 → 2550 | 270 → 298 |
| 新增 / 丢失输出 | 228 / 0 | 28 / 0 |
| 预测变化样本 | 252 | 31 |
| 类别翻转 | 24 | 3 |
| 投票未变但聚合预测变化 | 8 | 0 |
| LF 冲突 | 68 → 88 | 8 → 11 |
| 概率变化样本 | 2544 | 297 |
| 最大概率差的均值 | 0.025396 | 0.025479 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 20.00% | 22.63% |
| 全量 Macro-F1 | 31.14% | 34.51% |

验证集：修复 28 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_deficiency_lexicon | 766 | 91 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 430d6d62505af49d0faa14eef76c55a5defe58b4c464558f6fa59526cdc78b3e | 3788f165fc59f4e21eac5f0cd6d0d782b5e0f3068f118ec1e3947f76c77bb1b3 |
| results/lf_votes.csv | c3892ee8eeba37ccf0133f8c1dce2f71ffc922dae860d9af40203bfea34aee0e | 4756ca1c1aee3c927e6066c2d5339d6798c6b8a15ec4ca2d16faaaa042c74f2c |
| Snorkel/weak_labels.csv | 87ab61b77d411018767c121aba460a2e406b8cbfeaa0848179e9744f3c0fb867 | 0bd3a9ef867608d867f156dca0d064fed7d9cec701bd850bb5ef93ca47de1f0f |

</details>
