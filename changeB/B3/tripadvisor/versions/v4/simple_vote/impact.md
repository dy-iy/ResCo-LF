# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1313 | 180 |
| LF 覆盖 | 10386 → 10685 | 1525 → 1560 |
| LF 新增 / 丢失覆盖 | 299 / 0 | 35 / 0 |
| 聚合输出 | 10173 → 10264 | 1496 → 1509 |
| 新增 / 丢失输出 | 347 / 256 | 41 / 28 |
| 预测变化样本 | 610 | 70 |
| 类别翻转 | 7 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 300 → 654 | 36 → 80 |
| 概率变化样本 | 717 | 88 |
| 最大概率差的均值 | 0.025012 | 0.020765 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.69% | 79.18% |
| 全量 Macro-F1 | 78.79% | 81.46% |

验证集：修复 31 · 退化 22 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_service_misconduct | 798 | 122 |
| lf_neg_room_facility_lexicon | 609 | 83 |
| lf_neg_contrast_leadin_tail | 49 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 75f2b7322ab539baac0f1d53a7728fe47427515cdc286f5b261bace7ebe57f41 | b25706abfcf723606fcb86ebfc93a35e2e445e09d1b60b046d4eef52cd39e267 |
| results/lf_votes.csv | 05284f2a7ceae7b33e336308e34c44289c4b5b238e2ba984a9fcc8e045e49fd6 | 61b796da8de30a05ed407db1d8dda27376ff79b3de89d69302d7d0ab296504ea |
| simple_vote/weak_labels.csv | 3bb1916ec7886ce1512d061ffb569a1eaf8d698e63ea9fdc35024c6fae65663d | 8fca474e6cadaab38f1cc3605996af76834db91673cac35f4eb374be6fd2f7ff |

</details>
