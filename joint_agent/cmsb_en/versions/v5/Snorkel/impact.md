# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 192 | 23 |
| LF 覆盖 | 797 → 848 | 104 → 112 |
| LF 新增 / 丢失覆盖 | 81 / 30 | 11 / 3 |
| 聚合输出 | 797 → 848 | 104 → 112 |
| 新增 / 丢失输出 | 81 / 30 | 11 / 3 |
| 预测变化样本 | 113 | 14 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 12 | 1 → 1 |
| 概率变化样本 | 743 | 100 |
| 最大概率差的均值 | 0.017756 | 0.016663 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.08% | 36.15% |
| 全量 Macro-F1 | 46.79% | 49.77% |

验证集：修复 10 · 退化 2 · 新增误标 1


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
| Snorkel/metrics.json | bb3b9d33da1059b5b3c9a22e537914ae2baf2d1274e15127b673f3deba8444f9 | 39c060a3875469efd4a95703d2b7283f04d1e10e6ff5f62eb4bab6e0092531d8 |
| results/lf_votes.csv | c9fc63a3b2819cfa247443791a656d6a6194eb3f9b9e1944c4bced8991e5537a | 2f28881ade956a1c2c6016f2c994c7ee6ba71777127409714834a50be67e835b |
| Snorkel/weak_labels.csv | 3c672e77493ddb86d961f546ce459d1ec5968c00cb0a7cceb2f761466acd24c5 | d733e4a924d939f6041141f0a14639aeaa48c8384d6415981206c3a915e059bf |

</details>
