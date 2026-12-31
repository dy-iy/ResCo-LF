# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 67 | 17 |
| LF 覆盖 | 839 → 879 | 114 → 125 |
| LF 新增 / 丢失覆盖 | 42 / 2 | 12 / 1 |
| 聚合输出 | 839 → 879 | 114 → 125 |
| 新增 / 丢失输出 | 42 / 2 | 12 / 1 |
| 预测变化样本 | 50 | 14 |
| 类别翻转 | 6 | 1 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 19 → 16 | 2 → 1 |
| 概率变化样本 | 814 | 122 |
| 最大概率差的均值 | 0.016584 | 0.027865 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.23% | 38.08% |
| 全量 Macro-F1 | 45.59% | 50.34% |

验证集：修复 10 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_hashtag_banter | 6 | 3 |
| lf_new_sexist_notsexist_feminist_hostility | 45 | 8 |
| lf_new_nonsexist_reasoned_no_gender | 4 | 2 |
| lf_new_sexist_women_unfunny_neg | 7 | 3 |
| lf_new_nonsexist_respect_anti_mistreat | 5 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 92778d0d7ab09fbf53b10ea82d6bfdc73ef715a7f1d65dc0910f487f6be4a77b | c7dfe5e0d4d826bf7818f8075e4194720f136ad1a68406d908695016ffd263a1 |
| results/lf_votes.csv | 7442cc8d7d95f3ddf9430aab58d8011d7837f2188f56581afcae1ac944d02448 | 5909e980962d392539dae8d2c21490473e6d5eee56ba690ebc94f86e6327be6d |
| Snorkel/weak_labels.csv | dd232aa4c21c047e96f0fcf3380e644aa3be79fd2186842bcb81314ce3b33b9d | e1869b31b174b336025e1d4cdf389c40e625ed24bce665af49682ae796edbd6f |

</details>
