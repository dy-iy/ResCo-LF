# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 262 | 47 |
| LF 覆盖 | 466 → 668 | 57 → 88 |
| LF 新增 / 丢失覆盖 | 204 / 2 | 36 / 5 |
| 聚合输出 | 466 → 668 | 57 → 88 |
| 新增 / 丢失输出 | 204 / 2 | 36 / 5 |
| 预测变化样本 | 208 | 41 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 5 → 8 | 0 → 0 |
| 概率变化样本 | 643 | 90 |
| 最大概率差的均值 | 0.049302 | 0.068759 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 27.31% |
| 全量 Macro-F1 | 30.09% | 40.53% |

验证集：修复 21 · 退化 0 · 新增误标 15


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
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | f4646540601eebbaa64101693885355052a8e8d04267cd2b406500343ad3d465 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | 8ef2f1a640a1401eebd029e1a3818e60cd75695519bdc81bbf5341d7d0d41aac |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | 618caf5300af6e10371fefdba7687c10482969f48705124e40f3372e2b12ee28 |

</details>
