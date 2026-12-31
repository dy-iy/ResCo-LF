# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 187 | 31 |
| LF 覆盖 | 466 → 616 | 57 → 82 |
| LF 新增 / 丢失覆盖 | 155 / 5 | 26 / 1 |
| 聚合输出 | 466 → 616 | 57 → 82 |
| 新增 / 丢失输出 | 155 / 5 | 26 / 1 |
| 预测变化样本 | 165 | 29 |
| 类别翻转 | 5 | 2 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 5 → 9 | 0 → 0 |
| 概率变化样本 | 552 | 77 |
| 最大概率差的均值 | 0.031515 | 0.042140 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 25.38% |
| 全量 Macro-F1 | 30.09% | 38.49% |

验证集：修复 16 · 退化 0 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 6 | 3 |
| lf_new_sexist_firstperson_female_norm | 61 | 11 |
| lf_new_nonsexist_mkr_hashtag | 115 | 14 |
| lf_new_sexist_wife_home_role | 4 | 3 |
| lf_new_sexist_women_sports_exclusion | 6 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | 4525217218a7ebe7a4bebab96cd4722c79951c52c7ad31083d8c8e7d207682eb |
| results/lf_votes.csv | 83dab8f3a48ec643e85d8ca91e5a9c8de83f49e124d94895cb9a82abb0d7d52f | a9cbda5fca1e09c9897b9159b70e6723041eb81b4d272b7560cfcf8beb98df36 |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | 7f49cf6435ab99ad7e9b870457ef47dd4301d7cf6cbc28163f128a4e5d165a59 |

</details>
