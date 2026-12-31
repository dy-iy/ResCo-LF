# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 78 | 18 |
| LF 覆盖 | 644 → 683 | 87 → 101 |
| LF 新增 / 丢失覆盖 | 39 / 0 | 14 / 0 |
| 聚合输出 | 638 → 676 | 87 → 101 |
| 新增 / 丢失输出 | 39 / 1 | 14 / 0 |
| 预测变化样本 | 40 | 14 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 9 | 0 → 0 |
| 概率变化样本 | 40 | 14 |
| 最大概率差的均值 | 0.010971 | 0.026923 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.92% | 36.92% |
| 全量 Macro-F1 | 46.76% | 52.61% |

验证集：修复 13 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_girl_stereotype | 12 | 5 |
| lf_new_sexist_negative_eval_women | 9 | 2 |
| lf_new_sexist_gender_role_policing | 8 | 2 |
| lf_new_nonsexist_adaywithoutwomen | 50 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f03017d7cdadf1a662a268d9a4d1a01b47c97beebdd8714d116be4f31649eb12 | 57a0656361443d4f46602867a1eb71d43d3f0d4d23a3f1f7a3c6224dcc81309e |
| results/lf_votes.csv | 250f9d2731fdc9b3a4421c435790bc97db0d21e2ad6a72990289260695285684 | 6035dc471ca641a30d1f176e84757737d5fa8c4d5fada134edc105ec2e7ffb6d |
| simple_vote/weak_labels.csv | ee92b637dfd30e7efa938e32bd8cb05ab76276ab8b80395eccc073d9c9d89b60 | 525c0740cf7f05b28511bd0111e087ff52ba706f0bde2f63bf74605c2c485fd6 |

</details>
