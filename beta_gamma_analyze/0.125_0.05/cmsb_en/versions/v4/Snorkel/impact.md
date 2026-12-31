# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 95 | 18 |
| LF 覆盖 | 616 → 637 | 82 → 89 |
| LF 新增 / 丢失覆盖 | 44 / 23 | 12 / 5 |
| 聚合输出 | 616 → 637 | 82 → 89 |
| 新增 / 丢失输出 | 44 / 23 | 12 / 5 |
| 预测变化样本 | 67 | 17 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 7 | 0 → 0 |
| 概率变化样本 | 565 | 87 |
| 最大概率差的均值 | 0.013963 | 0.025120 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.38% | 28.46% |
| 全量 Macro-F1 | 38.49% | 42.34% |

验证集：修复 10 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_mkr_hashtag | 25 | 3 |
| lf_new_sexist_female_preference_rejection | 34 | 7 |
| lf_new_sexist_female_incompetence | 12 | 2 |
| lf_new_nonsexist_like_man_quote | 24 | 4 |
| lf_sexist_disclaimer | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4525217218a7ebe7a4bebab96cd4722c79951c52c7ad31083d8c8e7d207682eb | b3475c7f6f57b64550da3249bd843c0d1b21469f265bb967d6aae29473ce6152 |
| results/lf_votes.csv | a9cbda5fca1e09c9897b9159b70e6723041eb81b4d272b7560cfcf8beb98df36 | 1821c1c568f413b0539b6cacb318ef1c178e284039c34dea5c9b42ad6f6f0ec5 |
| Snorkel/weak_labels.csv | 7f49cf6435ab99ad7e9b870457ef47dd4301d7cf6cbc28163f128a4e5d165a59 | 67a325a8f881894575f88c4cfb7082323e5e2fa3c62bcf1b8a92a5b0ea013c9a |

</details>
