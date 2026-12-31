# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 262 | 47 |
| LF 覆盖 | 466 → 668 | 57 → 88 |
| LF 新增 / 丢失覆盖 | 204 / 2 | 36 / 5 |
| 聚合输出 | 461 → 660 | 57 → 88 |
| 新增 / 丢失输出 | 204 / 5 | 36 / 5 |
| 预测变化样本 | 209 | 41 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 8 | 0 → 0 |
| 概率变化样本 | 209 | 41 |
| 最大概率差的均值 | 0.057323 | 0.078846 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 31.15% |
| 全量 Macro-F1 | 29.82% | 44.87% |

验证集：修复 31 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 2 | 3 |
| lf_new_nonsexist_show_hashtag | 117 | 16 |
| lf_new_sexist_women_dismissal | 7 | 9 |
| lf_new_sexist_women_inferiority | 30 | 6 |
| lf_new_nonsexist_gender_maxim | 101 | 10 |
| lf_new_sexist_gender_role | 19 | 5 |
| lf_sexist_disclaimer | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | 1d4a45d165ea1725e9b5502a166248f33a51abf1cb3527c093fee725a70310a0 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | 8ef2f1a640a1401eebd029e1a3818e60cd75695519bdc81bbf5341d7d0d41aac |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | 113692db1d8733e845fa0036149e6e7fbc784580dca99c2add908be650006f57 |

</details>
