# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1364 | 163 |
| LF 覆盖 | 3059 → 3439 | 374 → 424 |
| LF 新增 / 丢失覆盖 | 451 / 71 | 58 / 8 |
| 聚合输出 | 2992 → 3377 | 364 → 414 |
| 新增 / 丢失输出 | 473 / 88 | 60 / 10 |
| 预测变化样本 | 570 | 71 |
| 类别翻转 | 9 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 91 → 107 | 16 → 16 |
| 概率变化样本 | 585 | 73 |
| 最大概率差的均值 | 0.033703 | 0.033318 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.26% | 33.24% |
| 全量 Macro-F1 | 41.24% | 47.41% |

验证集：修复 58 · 退化 5 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 172 | 22 |
| lf_neg_short_verdict_dismissal | 620 | 69 |
| lf_pos_attributive_quality | 233 | 38 |
| lf_neg_negation_critique | 126 | 16 |
| lf_pos_lexbalance_affect | 324 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d535a54db191409b7f7e9d7d636af8d18b3d9356a8c8202a2daa46db24feafa0 | dc447ef702f8dc63c974c0be703c56093a55c6bca96c665955bdac7ec6f66c2e |
| results/lf_votes.csv | 9db6e17d0908e3fccca9d60bb3aa759c6b2441f57c46b16e31d26f66ad38c454 | 9a50e09afbc596cf4acb8dd52eb34679d98518bf6b476658119da10fe086a263 |
| simple_vote/weak_labels.csv | 1f8735e96ed301a599fc65c530cdc890d8919ce24d4a85429c3764d8f99da4b1 | 753bb0d571942ca9879beab768ca61e5f1da2ddabb64436add447eb16080694c |

</details>
