# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 584 | 63 |
| LF 覆盖 | 2051 → 2308 | 250 → 282 |
| LF 新增 / 丢失覆盖 | 257 / 0 | 32 / 0 |
| 聚合输出 | 2051 → 2308 | 250 → 282 |
| 新增 / 丢失输出 | 257 / 0 | 32 / 0 |
| 预测变化样本 | 264 | 32 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 33 → 38 | 2 → 2 |
| 概率变化样本 | 1352 | 156 |
| 最大概率差的均值 | 0.009924 | 0.010115 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.00% | 55.40% |
| 全量 Macro-F1 | 75.67% | 79.06% |

验证集：修复 32 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_emotion_affection_balance_ham | 299 | 33 |
| lf_profanity_venting_ham | 97 | 10 |
| lf_plan_confirm_ham | 45 | 7 |
| lf_relational_care_phrase_ham | 266 | 24 |
| lf_mundane_self_action_ham | 75 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5624af7354a4bbd783233057937b42c8d449588e7d9f141ce89dffc699c5c63c | 86cf3312fe167e5ac9117941170ea3eb5d81772708100331c8b2569dfd0371ee |
| results/lf_votes.csv | a9608f86fddd23eae27e64c58fe9efd3474475d94e6e71a167ca20f46a11cafc | 4c08e9317725568628f2a29bb16e9d9cc7a43fba7de85885ad26ae70909f4e3b |
| Snorkel/weak_labels.csv | fb075845b70c00bf475b408b8917dfd87d1ae80bc394fcb0e754f195ca1d0c2c | a29999483df0e9e140000a078360d57e057e51fa79f9125f2c745e1e72ccd627 |

</details>
