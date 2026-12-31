# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 142 | 27 |
| LF 覆盖 | 466 → 559 | 57 → 73 |
| LF 新增 / 丢失覆盖 | 95 / 2 | 19 / 3 |
| 聚合输出 | 461 → 552 | 57 → 72 |
| 新增 / 丢失输出 | 97 / 6 | 19 / 4 |
| 预测变化样本 | 103 | 23 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 10 | 0 → 1 |
| 概率变化样本 | 104 | 23 |
| 最大概率差的均值 | 0.028113 | 0.044231 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 25.38% |
| 全量 Macro-F1 | 29.82% | 38.58% |

验证集：修复 17 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 2 | 3 |
| lf_new_nonsexist_mkr_show_talk | 68 | 9 |
| lf_new_sexist_role_prescription | 18 | 4 |
| lf_new_sexist_first_person_judgment | 52 | 7 |
| lf_new_sexist_gender_negative_gen | 23 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | 96cc016ef290031e317d8319106f589251eeb9b882604ab4d8a877be12de7276 |
| results/lf_votes.csv | ffab4ef7b5e434db3a78ca3fd0804d0ac0b53dc7b5f7629f498918297a4f094a | 6bd58bdbf9ecfab9a12ea97c8c07b15e6a29411039c1715e79425c8b8e1a9413 |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | 43774468c534f60d4f14c8f26b16a08a8f9771a984c19c6acf333866a7f71c09 |

</details>
