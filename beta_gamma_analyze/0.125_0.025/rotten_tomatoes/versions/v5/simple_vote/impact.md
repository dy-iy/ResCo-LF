# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1025 | 136 |
| LF 覆盖 | 3258 → 3479 | 403 → 445 |
| LF 新增 / 丢失覆盖 | 225 / 4 | 42 / 0 |
| 聚合输出 | 3171 → 3395 | 389 → 431 |
| 新增 / 丢失输出 | 242 / 18 | 44 / 2 |
| 预测变化样本 | 261 | 46 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 157 → 178 | 18 → 17 |
| 概率变化样本 | 288 | 48 |
| 最大概率差的均值 | 0.015154 | 0.021831 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.95% | 33.52% |
| 全量 Macro-F1 | 42.88% | 46.96% |

验证集：修复 40 · 退化 2 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_acclaim_pattern | 18 | 6 |
| lf_pos_warm_endorsement_lexicon | 625 | 75 |
| lf_neg_lexicon_tail_v2 | 350 | 45 |
| lf_neg_sarcastic_backhanded | 7 | 9 |
| lf_neg_explicit_pan_phrase | 60 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ceb21b7edd279e921f195e734ac731bde90a4419bbfca1fcb0cd676a7719bb7f | 039e90799a2367449d801bda0c02926f60ab96dc3524dd7e4679a912383dea8e |
| results/lf_votes.csv | f1bfdd2fe09c4151f8a4c630fff21f28599683d9ad99e20582a6e457b4018fd7 | 56408de344cb0a7d58f4af74dd29adc96cda1485288f8d3fa5c4fd1a1e714635 |
| simple_vote/weak_labels.csv | a5cdd9eb015c285439cb1db0615fe0c2ccbe56200324a0b144e134058cf91a15 | f662666fb9f831e732559a97e1095ac04e71b894ac85aecfebba32ef442de51d |

</details>
