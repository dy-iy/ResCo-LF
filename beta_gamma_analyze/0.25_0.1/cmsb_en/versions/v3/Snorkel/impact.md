# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 188 | 34 |
| LF 覆盖 | 466 → 632 | 57 → 85 |
| LF 新增 / 丢失覆盖 | 166 / 0 | 31 / 3 |
| 聚合输出 | 466 → 632 | 57 → 85 |
| 新增 / 丢失输出 | 166 / 0 | 31 / 3 |
| 预测变化样本 | 169 | 34 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 5 → 9 | 0 → 0 |
| 概率变化样本 | 604 | 85 |
| 最大概率差的均值 | 0.033332 | 0.047187 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 25.38% |
| 全量 Macro-F1 | 30.09% | 38.14% |

验证集：修复 17 · 退化 1 · 新增误标 14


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
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | 829d3a0f6c1402a6dba8daacf640e9d6c8f1de8ec2a5d0676c50ed7dde574425 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | ce1fc5fb83809bd10e854956efe4efe816a7150aa1029ba562417513562800a1 |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | 89de950d50d9a53ee63f408ec6c24749b5ca753c1c903a8ab509caa98a21ce95 |

</details>
