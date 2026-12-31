# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1012 | 123 |
| LF 覆盖 | 2988 → 3258 | 368 → 403 |
| LF 新增 / 丢失覆盖 | 284 / 14 | 35 / 0 |
| 聚合输出 | 2919 → 3171 | 360 → 389 |
| 新增 / 丢失输出 | 309 / 57 | 37 / 8 |
| 预测变化样本 | 371 | 45 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 102 → 157 | 10 → 18 |
| 概率变化样本 | 403 | 45 |
| 最大概率差的均值 | 0.021874 | 0.020579 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.32% | 29.95% |
| 全量 Macro-F1 | 39.31% | 42.88% |

验证集：修复 30 · 退化 2 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 247 | 22 |
| lf_neg_mild_derivative | 377 | 50 |
| lf_neg_deficit_lacks | 209 | 21 |
| lf_pos_turn_tail_balance | 204 | 29 |
| lf_neg_promise_unfulfilled | 54 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ba99a9d8ac82234787cab9201ad11ed134e9acdd5eb221ed36ebf6dd2e59aeff | ceb21b7edd279e921f195e734ac731bde90a4419bbfca1fcb0cd676a7719bb7f |
| results/lf_votes.csv | 92041c37021b59c7ed4c18aea4a46a421f064e6134732d9e23b6ccdd0eb64b01 | f1bfdd2fe09c4151f8a4c630fff21f28599683d9ad99e20582a6e457b4018fd7 |
| simple_vote/weak_labels.csv | cf2bf6de00d9dab2890aae9bdebd41a5a6acafccb5243efe19358aa38761d917 | a5cdd9eb015c285439cb1db0615fe0c2ccbe56200324a0b144e134058cf91a15 |

</details>
