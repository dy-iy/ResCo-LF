# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 192 | 23 |
| LF 覆盖 | 797 → 848 | 104 → 112 |
| LF 新增 / 丢失覆盖 | 81 / 30 | 11 / 3 |
| 聚合输出 | 790 → 840 | 103 → 112 |
| 新增 / 丢失输出 | 84 / 34 | 12 / 3 |
| 预测变化样本 | 118 | 15 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 12 | 1 → 1 |
| 概率变化样本 | 122 | 15 |
| 最大概率差的均值 | 0.033096 | 0.027564 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.46% | 42.31% |
| 全量 Macro-F1 | 53.12% | 56.98% |

验证集：修复 11 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_tv_banter | 33 | 3 |
| lf_nonsexist_gender_question | 69 | 8 |
| lf_sexist_kitchen_role | 11 | 2 |
| lf_sexist_group_negative_general | 6 | 1 |
| lf_nonsexist_affirm_woman_ability | 74 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 91f06f171895ad9e45ff21c3bab3218f230fa2d4d6b93b31049a9c72ee7583ea | 90146d889ea4725256ee606b51737e6f68c9581d8e90d98d42d3e696e4c1c1fb |
| results/lf_votes.csv | c9fc63a3b2819cfa247443791a656d6a6194eb3f9b9e1944c4bced8991e5537a | 2f28881ade956a1c2c6016f2c994c7ee6ba71777127409714834a50be67e835b |
| simple_vote/weak_labels.csv | 10d099de4e7a5f200a1fd2fa8cf5d7ff41023359d57fdc5e764d1c58fdfb52da | b29d85bfe65b241520d788c64e3536e3628f2d66fd98a81831026047aef500a8 |

</details>
