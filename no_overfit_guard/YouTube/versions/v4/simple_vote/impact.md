# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 56 | 13 |
| LF 覆盖 | 979 → 990 | 91 → 97 |
| LF 新增 / 丢失覆盖 | 11 / 0 | 6 / 0 |
| 聚合输出 | 967 → 977 | 90 → 96 |
| 新增 / 丢失输出 | 11 / 1 | 6 / 0 |
| 预测变化样本 | 12 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 18 | 1 → 1 |
| 概率变化样本 | 12 | 6 |
| 最大概率差的均值 | 0.003559 | 0.025000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.17% | 79.17% |
| 全量 Macro-F1 | 84.75% | 88.11% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_search_direct_promo | 17 | 3 |
| lf_link_shortener_or_anchor | 12 | 3 |
| lf_comment_upvote_plea | 10 | 3 |
| lf_allcaps_checkout_shout | 18 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 32ac9546ddc1380368f578f784c522d279b8c1e1fdf00527796b9db7b6189378 | 82701ed9f8e2f3a2f8d8482e732862e38caf771e7042abf143ce48fe5bdea115 |
| results/lf_votes.csv | 00988b7833e84ce13e550ddb13bc75b2694a838a76babfe946f3578f5b228d95 | 2fbaaf19e7c4095b9b63b245ed481eaeb97a562693ac4a5d2fd2c359547e8d5b |
| simple_vote/weak_labels.csv | e292529be6b49110ca4b7e467fb4c64836326c0f42f4b46312710d092f96ef77 | 0d7fd0bcb646aebb7be6d66b14df984cff79ad098b8afd45f6d0b1b5e6097bfc |

</details>
