# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2254 | 325 |
| LF 覆盖 | 11218 → 10386 | 1616 → 1525 |
| LF 新增 / 丢失覆盖 | 124 / 956 | 23 / 114 |
| 聚合输出 | 10872 → 10173 | 1566 → 1496 |
| 新增 / 丢失输出 | 321 / 1020 | 55 / 125 |
| 预测变化样本 | 1370 | 188 |
| 类别翻转 | 29 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 537 → 300 | 75 → 36 |
| 概率变化样本 | 1421 | 200 |
| 最大概率差的均值 | 0.053577 | 0.053279 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.49% | 78.69% |
| 全量 Macro-F1 | 75.02% | 78.79% |

验证集：修复 51 · 退化 84 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 288 | 37 |
| lf_pos_lexicon_net | 1627 | 230 |
| lf_neg_verdict_tail_lex | 481 | 83 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d3fda88515b9f79bf8d3a89b69e6bb2d9a42afeef2d32be36885f08745606da6 | 75f2b7322ab539baac0f1d53a7728fe47427515cdc286f5b261bace7ebe57f41 |
| results/lf_votes.csv | 2bfb2d3801ecb3f991dc4671fcda79fdfc4adf9300221fb731a1b169668c4010 | 05284f2a7ceae7b33e336308e34c44289c4b5b238e2ba984a9fcc8e045e49fd6 |
| simple_vote/weak_labels.csv | 21999f227f38a3b9df1de0c910a68c1b954fca9636fa6ccaed780e0f65ddb246 | 3bb1916ec7886ce1512d061ffb569a1eaf8d698e63ea9fdc35024c6fae65663d |

</details>
