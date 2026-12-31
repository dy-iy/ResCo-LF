# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 526 | 58 |
| LF 覆盖 | 1997 → 2322 | 232 → 270 |
| LF 新增 / 丢失覆盖 | 325 / 0 | 38 / 0 |
| 聚合输出 | 1975 → 2269 | 230 → 265 |
| 新增 / 丢失输出 | 336 / 42 | 39 / 4 |
| 预测变化样本 | 378 | 43 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 22 → 68 | 2 → 8 |
| 概率变化样本 | 382 | 45 |
| 最大概率差的均值 | 0.021894 | 0.020501 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.53% | 19.81% |
| 全量 Macro-F1 | 25.33% | 30.91% |

验证集：修复 36 · 退化 1 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_lexicon_balance_v2 | 526 | 58 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d4e8b590f4bb23a8c6d890b6efefe95eed34e868d66ec6dfe17d4bc73277d830 | 42c08286faef25169f413cafa1eb623e6ad2b4dd78bc5cc84f00f9d4b2c3a567 |
| results/lf_votes.csv | d05036084e09cd4cbc49b4aba68c5c460768433e63b9baa5a4235cd818b57904 | c3892ee8eeba37ccf0133f8c1dce2f71ffc922dae860d9af40203bfea34aee0e |
| simple_vote/weak_labels.csv | 86030ce6877f2c0916c6f282d0f47adee5ab40ce8dfac8fe71fea09068b7a020 | 8609a164c860b1653db196246ac93b6d12775f9be3510f31afd941d199d84bcc |

</details>
