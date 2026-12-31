# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 169 | 29 |
| LF 覆盖 | 466 → 615 | 57 → 81 |
| LF 新增 / 丢失覆盖 | 150 / 1 | 26 / 2 |
| 聚合输出 | 466 → 615 | 57 → 81 |
| 新增 / 丢失输出 | 150 / 1 | 26 / 2 |
| 预测变化样本 | 154 | 28 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 5 → 8 | 0 → 0 |
| 概率变化样本 | 588 | 80 |
| 最大概率差的均值 | 0.028729 | 0.038845 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 24.62% |
| 全量 Macro-F1 | 30.09% | 37.37% |

验证集：修复 14 · 退化 0 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 1 | 2 |
| lf_nonsexist_tv_reality_fandom | 116 | 14 |
| lf_sexist_negative_generalization | 37 | 7 |
| lf_sexist_domain_gatekeeping | 9 | 3 |
| lf_sexist_role_enforcement | 10 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | 65c528c5c3123ee3e8af551940e293f076e4a62bd2cac55006315d3f782f1eb1 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | 57ef12c156f6c0027d82ba7bfaec1d24527dcd74646747be83c7a460c8140303 |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | ff42be5499644c626f3d3295bb2a51dd0d38d4be067568696369ffa54ea8f0e4 |

</details>
