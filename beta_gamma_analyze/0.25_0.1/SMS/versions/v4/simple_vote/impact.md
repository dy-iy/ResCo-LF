# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1139 | 134 |
| LF 覆盖 | 2531 → 3008 | 299 → 354 |
| LF 新增 / 丢失覆盖 | 477 / 0 | 55 / 0 |
| 聚合输出 | 2527 → 3002 | 299 → 354 |
| 新增 / 丢失输出 | 477 / 2 | 55 / 0 |
| 预测变化样本 | 479 | 55 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 20 | 1 → 1 |
| 概率变化样本 | 482 | 55 |
| 最大概率差的均值 | 0.052585 | 0.055000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.40% | 70.20% |
| 全量 Macro-F1 | 83.15% | 88.24% |

验证集：修复 54 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_short_casual_no_promo | 855 | 97 |
| lf_spam_adult_promo | 18 | 3 |
| lf_ham_personal_emotion_narrative | 192 | 25 |
| lf_ham_gud_care_culture | 152 | 19 |
| lf_ham_affection_wellwish | 131 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | be8b68b2a83bbf04d7f54ed0ca65220ea41fa88983915edc1cc2cd324592f996 | cbe34ca381b8c013f2ae5901af2847a3324b7676ede721975bd4878adf31fac2 |
| results/lf_votes.csv | fd4987e54683a42acc990c53e09fff59f0230e491f3b9a02d08f5a9cc9e35695 | caf139f732a606a5a9f0df4758cf2f6dd34a2cd53213a8b2fcae0e9c3e83953b |
| simple_vote/weak_labels.csv | b5b084bda31b3201aedccd1472497f220d4e54f650bbac552a4475a345ee317e | 097ce44356f58b0ee72d23779ce64179b4ee99852fd4e4f71eef125b2b82e67f |

</details>
