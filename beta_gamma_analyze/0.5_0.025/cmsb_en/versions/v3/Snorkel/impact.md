# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 142 | 27 |
| LF 覆盖 | 466 → 559 | 57 → 73 |
| LF 新增 / 丢失覆盖 | 95 / 2 | 19 / 3 |
| 聚合输出 | 466 → 559 | 57 → 73 |
| 新增 / 丢失输出 | 95 / 2 | 19 / 3 |
| 预测变化样本 | 103 | 23 |
| 类别翻转 | 6 | 1 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 5 → 10 | 0 → 1 |
| 概率变化样本 | 532 | 73 |
| 最大概率差的均值 | 0.025324 | 0.042368 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 22.69% |
| 全量 Macro-F1 | 30.09% | 35.13% |

验证集：修复 10 · 退化 1 · 新增误标 10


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
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | 9bfecd725da9872019a29fbea3f7a827657d9da66d816386306ef71efe4ca520 |
| results/lf_votes.csv | ffab4ef7b5e434db3a78ca3fd0804d0ac0b53dc7b5f7629f498918297a4f094a | 6bd58bdbf9ecfab9a12ea97c8c07b15e6a29411039c1715e79425c8b8e1a9413 |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | 2677d033210ed20309a18da0b1ae15a2029ea4a93dcddc532f64122411aee349 |

</details>
