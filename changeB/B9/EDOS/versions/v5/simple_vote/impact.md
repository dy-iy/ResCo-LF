# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 846 | 118 |
| LF 覆盖 | 3734 → 4169 | 560 → 611 |
| LF 新增 / 丢失覆盖 | 504 / 69 | 64 / 13 |
| 聚合输出 | 3705 → 4134 | 554 → 605 |
| 新增 / 丢失输出 | 515 / 86 | 66 / 15 |
| 预测变化样本 | 601 | 82 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 34 → 44 | 6 → 6 |
| 概率变化样本 | 610 | 82 |
| 最大概率差的均值 | 0.021655 | 0.020750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.70% | 28.10% |
| 全量 Macro-F1 | 37.59% | 41.09% |

验证集：修复 52 · 退化 4 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 39 | 7 |
| lf_new_not_sexist_social_media | 93 | 16 |
| lf_new_sexist_sexual_derision | 99 | 17 |
| lf_new_sexist_dehumanizing_lexicon | 23 | 6 |
| lf_new_not_sexist_relationship_discussion | 500 | 56 |
| lf_new_sexist_generic_claims | 59 | 13 |
| lf_new_not_sexist_egalitarian_lexicon | 69 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 05f558bbb797c2d8ffc4a936fbc1a160a5d7e9b52eff64e4c9a8af0ff3d0943e | 0cf3c05e6c8b57f7b8735320a1211aea956faeea34c9aabf43e2288013b6b31b |
| results/lf_votes.csv | 006451074ba9feef253e8f697cf9cc4b3c7bf550b9c6a4fedc8c4f769c2fe7e3 | 9601f175a4241cb84b253a1da0f62521571890ca6ed98e54fe1663ed14f38898 |
| simple_vote/weak_labels.csv | 45b6016f898a742f230d1a0db120ab30678c319bda10da22c1f5f5fa56b34c1f | 0f5a441ff5aa171664a107a8c73b2fb0d153e544889417423d0b32f9d410ae46 |

</details>
