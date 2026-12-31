# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1867 | 273 |
| LF 覆盖 | 10685 → 10863 | 1560 → 1583 |
| LF 新增 / 丢失覆盖 | 262 / 84 | 37 / 14 |
| 聚合输出 | 10264 → 10238 | 1509 → 1493 |
| 新增 / 丢失输出 | 416 / 442 | 53 / 69 |
| 预测变化样本 | 886 | 125 |
| 类别翻转 | 28 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 654 → 1090 | 80 → 155 |
| 概率变化样本 | 1082 | 157 |
| 最大概率差的均值 | 0.035374 | 0.036671 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.18% | 77.27% |
| 全量 Macro-F1 | 81.46% | 81.27% |

验证集：修复 26 · 退化 61 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 190 | 28 |
| lf_neg_service_billing_lex | 321 | 54 |
| lf_neg_negated_positive_lex | 1545 | 215 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b25706abfcf723606fcb86ebfc93a35e2e445e09d1b60b046d4eef52cd39e267 | e5aced23896c1d163a25cf84a54fddbf57363bef27df64f7c7776246c9a30984 |
| results/lf_votes.csv | 61b796da8de30a05ed407db1d8dda27376ff79b3de89d69302d7d0ab296504ea | 309f6de44588cb00ebf4a68df58fa029d4790a49e5541706cc5a2102eee5b5d8 |
| simple_vote/weak_labels.csv | 8fca474e6cadaab38f1cc3605996af76834db91673cac35f4eb374be6fd2f7ff | 29405f7bedd52941397871a61c464ad7a5515ab19059015aa3edf507e9df0a61 |

</details>
