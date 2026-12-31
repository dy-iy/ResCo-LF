# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 214 | 35 |
| LF 覆盖 | 466 → 612 | 57 → 83 |
| LF 新增 / 丢失覆盖 | 158 / 12 | 29 / 3 |
| 聚合输出 | 466 → 612 | 57 → 83 |
| 新增 / 丢失输出 | 158 / 12 | 29 / 3 |
| 预测变化样本 | 174 | 32 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 6 | 0 → 0 |
| 概率变化样本 | 597 | 83 |
| 最大概率差的均值 | 0.038535 | 0.048199 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 25.77% |
| 全量 Macro-F1 | 30.09% | 38.77% |

验证集：修复 17 · 退化 0 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_disclaimer | 11 | 2 |
| lf_new_nonsexist_link_women_topic | 4 | 2 |
| lf_new_nonsexist_mkr_banter | 117 | 16 |
| lf_new_sexist_women_expectation | 30 | 7 |
| lf_new_nonsexist_quote_aphorism | 40 | 5 |
| lf_new_sexist_domestic_role | 10 | 4 |
| lf_new_sexist_aptitude_domain | 3 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | bba015957ccf53b6a3fec8871c1956a89cd35085311b72d3917fedc4745f1933 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | 6c651bf717cef1d75b0f62678b8ed05daa856f7dfe169556bb3cddc2d17a24d1 |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | 560307cb4caf2a949f73753d6603e70263da7ffa6965de2be0ec301f873ac212 |

</details>
