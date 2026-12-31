# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 188 | 34 |
| LF 覆盖 | 466 → 632 | 57 → 85 |
| LF 新增 / 丢失覆盖 | 166 / 0 | 31 / 3 |
| 聚合输出 | 461 → 623 | 57 → 85 |
| 新增 / 丢失输出 | 165 / 3 | 31 / 3 |
| 预测变化样本 | 168 | 34 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 9 | 0 → 0 |
| 概率变化样本 | 168 | 34 |
| 最大概率差的均值 | 0.046078 | 0.065385 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 29.23% |
| 全量 Macro-F1 | 29.82% | 42.78% |

验证集：修复 27 · 退化 1 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_realitytv_comment | 118 | 16 |
| lf_new_sexist_prescriptive_roles | 66 | 11 |
| lf_new_sexist_competence_denial | 5 | 3 |
| lf_new_sexist_women_generalization_neg | 2 | 1 |
| lf_sexist_disclaimer | 0 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | 8e6d616c11bf5d00113d80fa8c760928ce0089a9d24b7ce7a5e29efd96b3f5a4 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | ce1fc5fb83809bd10e854956efe4efe816a7150aa1029ba562417513562800a1 |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | 2b63bd77a2985b0fa5916bd496de3add00738ef7cfe7817a14d61796ec9006b8 |

</details>
