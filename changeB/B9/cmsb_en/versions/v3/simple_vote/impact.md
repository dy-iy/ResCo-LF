# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 214 | 35 |
| LF 覆盖 | 466 → 612 | 57 → 83 |
| LF 新增 / 丢失覆盖 | 158 / 12 | 29 / 3 |
| 聚合输出 | 461 → 607 | 57 → 83 |
| 新增 / 丢失输出 | 161 / 15 | 29 / 3 |
| 预测变化样本 | 176 | 32 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 6 | 0 → 0 |
| 概率变化样本 | 176 | 32 |
| 最大概率差的均值 | 0.048089 | 0.061538 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 29.23% |
| 全量 Macro-F1 | 29.82% | 42.63% |

验证集：修复 26 · 退化 0 · 新增误标 3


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
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | 3aed131fec36a0185d4d34391806de28e17b29fe0457120102cc9c558b75b911 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | 6c651bf717cef1d75b0f62678b8ed05daa856f7dfe169556bb3cddc2d17a24d1 |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | b948b1de68458386d5d2fdb14f7b4527384a59029d3ce4952208b8b9155afb22 |

</details>
