# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 438 | 65 |
| LF 覆盖 | 466 → 862 | 57 → 115 |
| LF 新增 / 丢失覆盖 | 398 / 2 | 60 / 2 |
| 聚合输出 | 461 → 849 | 57 → 115 |
| 新增 / 丢失输出 | 397 / 9 | 60 / 2 |
| 预测变化样本 | 406 | 63 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 14 | 0 → 0 |
| 概率变化样本 | 407 | 63 |
| 最大概率差的均值 | 0.111538 | 0.123077 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 40.38% |
| 全量 Macro-F1 | 29.82% | 53.45% |

验证集：修复 55 · 退化 0 · 新增误标 6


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
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | e5fdc3d097b8cdb71cfafb546f626428a614560bf7c2506b966c0a4e3aff7bae |
| results/lf_votes.csv | ffab4ef7b5e434db3a78ca3fd0804d0ac0b53dc7b5f7629f498918297a4f094a | 259e823e94722d6a58790c598f0b8a02bc49d681373fac75ca48697ea7d46884 |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | 3ae2fc1a22a20c48c61fea106155c5a4badb7f1cf6e4e78c0e302befbeb11a2b |

</details>
