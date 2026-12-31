# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 169 | 29 |
| LF 覆盖 | 466 → 615 | 57 → 81 |
| LF 新增 / 丢失覆盖 | 150 / 1 | 26 / 2 |
| 聚合输出 | 461 → 607 | 57 → 81 |
| 新增 / 丢失输出 | 150 / 4 | 26 / 2 |
| 预测变化样本 | 154 | 28 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 8 | 0 → 0 |
| 概率变化样本 | 154 | 28 |
| 最大概率差的均值 | 0.042238 | 0.053846 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 28.46% |
| 全量 Macro-F1 | 29.82% | 42.12% |

验证集：修复 24 · 退化 0 · 新增误标 2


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
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | bc8338386232dd5102a468c3df0348c92cedd8c3fc45cf7309b816299414bf02 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | 57ef12c156f6c0027d82ba7bfaec1d24527dcd74646747be83c7a460c8140303 |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | 9f3fb808e5a29a89966a61275e1b916ad72f6c5ed17463f5525677b2b0d46820 |

</details>
