# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 766 | 91 |
| LF 覆盖 | 2322 → 2550 | 270 → 298 |
| LF 新增 / 丢失覆盖 | 228 / 0 | 28 / 0 |
| 聚合输出 | 2269 → 2493 | 265 → 291 |
| 新增 / 丢失输出 | 244 / 20 | 29 / 3 |
| 预测变化样本 | 264 | 32 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 68 → 88 | 8 → 11 |
| 概率变化样本 | 265 | 33 |
| 最大概率差的均值 | 0.014866 | 0.014789 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.81% | 22.16% |
| 全量 Macro-F1 | 30.91% | 33.84% |

验证集：修复 26 · 退化 1 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_deficiency_lexicon | 766 | 91 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 42c08286faef25169f413cafa1eb623e6ad2b4dd78bc5cc84f00f9d4b2c3a567 | bb1662a21faa6884d0f5845313ec17bde580e8715388c798a4d679e4550a5c0d |
| results/lf_votes.csv | c3892ee8eeba37ccf0133f8c1dce2f71ffc922dae860d9af40203bfea34aee0e | 4756ca1c1aee3c927e6066c2d5339d6798c6b8a15ec4ca2d16faaaa042c74f2c |
| simple_vote/weak_labels.csv | 8609a164c860b1653db196246ac93b6d12775f9be3510f31afd941d199d84bcc | 75f7622582c4451ccdc8ecb732bf9da36079cdc85f11f86241ecd2206cd7de2c |

</details>
