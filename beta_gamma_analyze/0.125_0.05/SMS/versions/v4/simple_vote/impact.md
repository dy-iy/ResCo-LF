# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1187 | 121 |
| LF 覆盖 | 2061 → 2596 | 249 → 300 |
| LF 新增 / 丢失覆盖 | 535 / 0 | 51 / 0 |
| 聚合输出 | 2055 → 2593 | 248 → 299 |
| 新增 / 丢失输出 | 538 / 0 | 52 / 1 |
| 预测变化样本 | 538 | 53 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 15 | 1 → 2 |
| 概率变化样本 | 538 | 53 |
| 最大概率差的均值 | 0.058630 | 0.052333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.40% | 59.40% |
| 全量 Macro-F1 | 76.06% | 82.84% |

验证集：修复 51 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_bulk_billing_spam | 58 | 9 |
| lf_discourse_slang_ham | 602 | 72 |
| lf_personal_question_ham | 360 | 26 |
| lf_url_commercial_spam | 101 | 7 |
| lf_laughter_interject_ham | 170 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c71f5c319bec3b95ddd66982f5dd88860440c20fd19f36ce76b7c94ec077adeb | 463f70956b11155e5d67e5620af5eeda4493a2d22af31bb001eb4c9dd79a231e |
| results/lf_votes.csv | 001fbbb14e8b2b703eddda8f08d5f0d904d9e4b5d71403b50fbc9ab7993331bb | d78a22607fec78e95e5cc52c1bbcb3d738ab1ffe48e95acb69caa1fc604b7fc5 |
| simple_vote/weak_labels.csv | b64e6bc034ad498b2ac107206e5f67aeb06812372af715cccf478e8f07350fa8 | 0480482b0168ebcab33a2f6781fd606d4b781601688cd6824e20d51fc703a230 |

</details>
