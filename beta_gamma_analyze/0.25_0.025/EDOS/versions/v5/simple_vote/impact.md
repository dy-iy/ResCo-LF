# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 974 | 143 |
| LF 覆盖 | 3363 → 3982 | 504 → 601 |
| LF 新增 / 丢失覆盖 | 619 / 0 | 97 / 0 |
| 聚合输出 | 3338 → 3940 | 502 → 594 |
| 新增 / 丢失输出 | 623 / 21 | 97 / 5 |
| 预测变化样本 | 644 | 102 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 31 → 61 | 2 → 7 |
| 概率变化样本 | 652 | 102 |
| 最大概率差的均值 | 0.023029 | 0.025500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 23.00% | 26.90% |
| 全量 Macro-F1 | 31.99% | 35.83% |

验证集：修复 80 · 退化 2 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_misogyny_contempt_lexicon | 83 | 17 |
| lf_not_sexist_positive_women_lexicon | 877 | 122 |
| lf_sexist_group_essentializing | 28 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2f7a4c2e7d14082ca2fcf417182d81648d55f38db94170352416c61851903efc | 272e78902c949e418616c93444187898afc2376aeb2b4773847634ab75566105 |
| results/lf_votes.csv | ad24b944d0025a7c8e0de0fbcf8399280e8b1edbd1e854d960c3ea05a7c0e415 | 57f3fa204ee34ada489a01869207fa2518c5316d86fec5632793141fbf2b56f5 |
| simple_vote/weak_labels.csv | 3f760f3a1829b924d2c6b5ddc2ea213ce78bc3c29917bd0ea65433878cf8be47 | 0cc908d7376d851a03a36fa960ad28e7985bdce023006b9fab745b05ae68c79a |

</details>
