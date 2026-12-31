# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 974 | 143 |
| LF 覆盖 | 3363 → 3982 | 504 → 601 |
| LF 新增 / 丢失覆盖 | 619 / 0 | 97 / 0 |
| 聚合输出 | 3363 → 3982 | 504 → 601 |
| 新增 / 丢失输出 | 619 / 0 | 97 / 0 |
| 预测变化样本 | 681 | 101 |
| 类别翻转 | 62 | 4 |
| 投票未变但聚合预测变化 | 43 | 3 |
| LF 冲突 | 31 → 61 | 2 → 7 |
| 概率变化样本 | 3982 | 601 |
| 最大概率差的均值 | 0.019579 | 0.020570 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.75% | 25.90% |
| 全量 Macro-F1 | 27.16% | 31.84% |

验证集：修复 83 · 退化 0 · 新增误标 18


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
| Snorkel/metrics.json | 9455b3e4cac7a56986b31ce2f14f1afe4cc72c4f7f0254c9275e869bd463381b | 6bd0b7fd0048a01fd77756c1bd578633b5cfb5ca4709668df21e861a4619f9df |
| results/lf_votes.csv | ad24b944d0025a7c8e0de0fbcf8399280e8b1edbd1e854d960c3ea05a7c0e415 | 57f3fa204ee34ada489a01869207fa2518c5316d86fec5632793141fbf2b56f5 |
| Snorkel/weak_labels.csv | 88e7bd1f4ce605d2c1023c08f08ed5c8aadf6fea0048459d8c20e10349952a21 | cc90acfaa269360ea88fefab81dc2ecddb47f25041e3611153f8f62d79460844 |

</details>
