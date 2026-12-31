# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 438 | 65 |
| LF 覆盖 | 466 → 862 | 57 → 115 |
| LF 新增 / 丢失覆盖 | 398 / 2 | 60 / 2 |
| 聚合输出 | 466 → 862 | 57 → 115 |
| 新增 / 丢失输出 | 398 / 2 | 60 / 2 |
| 预测变化样本 | 435 | 65 |
| 类别翻转 | 35 | 3 |
| 投票未变但聚合预测变化 | 14 | 1 |
| LF 冲突 | 5 → 14 | 0 → 0 |
| 概率变化样本 | 840 | 114 |
| 最大概率差的均值 | 0.064335 | 0.071105 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 40.38% |
| 全量 Macro-F1 | 30.09% | 53.45% |

验证集：修复 56 · 退化 1 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 2 | 3 |
| lf_new_nonsexist_no_gender_terms | 338 | 43 |
| lf_new_sexist_prescriptive_role | 61 | 13 |
| lf_new_sexist_competence_dismissal | 8 | 5 |
| lf_new_sexist_group_devalue_lex | 34 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | a521c6f33f5a059552b54da5b01fb6f454d9e1a98305642c9e011c581a110f99 |
| results/lf_votes.csv | ffab4ef7b5e434db3a78ca3fd0804d0ac0b53dc7b5f7629f498918297a4f094a | 259e823e94722d6a58790c598f0b8a02bc49d681373fac75ca48697ea7d46884 |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | 79ef6d4db9e651c9275c274ef37886d2aa3b8b4e7fcac2ae0905f2dc617e606a |

</details>
