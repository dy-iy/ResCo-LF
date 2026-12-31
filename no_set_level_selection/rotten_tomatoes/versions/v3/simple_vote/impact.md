# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 711 | 116 |
| LF 覆盖 | 2661 → 2712 | 325 → 345 |
| LF 新增 / 丢失覆盖 | 141 / 90 | 35 / 15 |
| 聚合输出 | 2552 → 2642 | 312 → 335 |
| 新增 / 丢失输出 | 195 / 105 | 42 / 19 |
| 预测变化样本 | 300 | 61 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 151 → 110 | 15 → 13 |
| 概率变化样本 | 318 | 62 |
| 最大概率差的均值 | 0.017597 | 0.028951 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.04% | 26.67% |
| 全量 Macro-F1 | 36.94% | 40.35% |

验证集：修复 37 · 退化 9 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_praise | 212 | 28 |
| lf_pos_lexicon_endorsement | 355 | 55 |
| lf_pos_quality_affirmation | 58 | 17 |
| lf_neg_lexicon_weighted | 73 | 14 |
| lf_neg_end_verdict | 67 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4ef000a3542e2156a5d9b9156c832f87a25a56017afaba61a4db7fe503315eea | d12044900069255c4f016245ed46f9cc3d5c9e199fe02fb97f9433df6ddfdfc2 |
| results/lf_votes.csv | eb2f8e39d4e001bfe7f47a8bf038c090cd45d40b76f57996dfcdff03353d4c28 | 87a713c205f273c7592066c4ff8de7f1f3603ae536eb1062e1afb00ed7393975 |
| simple_vote/weak_labels.csv | f0888395fdc9d74b0a31d1b5a8202333ed0b774bbff9b579bd28458ddffaaecd | 888964d703f71e77ca9ca8b571b0a2241501773333e230ffff3f690414c9b9f1 |

</details>
