# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 6769 | 839 |
| LF 覆盖 | 9635 → 9244 | 1217 → 1174 |
| LF 新增 / 丢失覆盖 | 22 / 413 | 2 / 45 |
| 聚合输出 | 9469 → 8973 | 1180 → 1127 |
| 新增 / 丢失输出 | 38 / 534 | 8 / 61 |
| 预测变化样本 | 583 | 71 |
| 类别翻转 | 11 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 293 → 334 | 52 → 57 |
| 概率变化样本 | 624 | 75 |
| 最大概率差的均值 | 0.023427 | 0.021828 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.71% | 76.12% |
| 全量 Macro-F1 | 60.70% | 65.46% |

验证集：修复 7 · 退化 58 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_prof_role_lexicon | 6715 | 829 |
| lf_apply_via_link_pitch | 60 | 7 |
| lf_anonymous_boilerplate_duties | 23 | 8 |
| lf_cv_email_fast_processing | 13 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 04cda672cdaa2518a9f635f03a2b6c0343c7f8c938ac526c056df28ac2db6e6c | c2f2f3573d9f2930e428ad1b8c1ca1f6de54ed4bdb4847d48664cb6df9c9dcdd |
| results/lf_votes.csv | f4c2f7c5d8346d85a42b95ccbcf96fc88bf900ab8021252a6ea3633eb11dc82c | bc395a8237b04658613a4cfe2f2ccb2953b6abfeda398c8572607ecc68fd4828 |
| simple_vote/weak_labels.csv | ead176935eda050c437067eec734efe53bbaed139b700c05a608dd831e638f41 | 0992f085094760155f7849dfe43dce09243768370efebddd4a6833565c92ca8d |

</details>
