# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1185 | 232 |
| LF 覆盖 | 961 → 1759 | 77 → 262 |
| LF 新增 / 丢失覆盖 | 864 / 66 | 195 / 10 |
| 聚合输出 | 953 → 1749 | 76 → 260 |
| 新增 / 丢失输出 | 864 / 68 | 195 / 11 |
| 预测变化样本 | 932 | 207 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 39 | 2 → 3 |
| 概率变化样本 | 932 | 207 |
| 最大概率差的均值 | 0.041177 | 0.064919 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.43% | 16.17% |
| 全量 Macro-F1 | 18.97% | 49.80% |

验证集：修复 196 · 退化 8 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 111 | 16 |
| lf_reward_code_scam | 37 | 9 |
| lf_shortlink_referral | 9 | 4 |
| lf_short_product_question | 903 | 119 |
| lf_banter_insult_short | 189 | 100 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6e491d89795f8b1788c6c27745cbdefe78892587353732e1f8b891ca5d6c2b77 | 5db6c4e2269b32b7be707ada8d7f15615c304cc033924cc16ada0c86d426f2a8 |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 678099bbfc2ea0854520ebb084648c848dcad01ba0a4e7ff212044d3c3f8ae8b |
| simple_vote/weak_labels.csv | 7eb773ad2fb17331ae4d992f7dd152aad8a99052848494a6a3e7fb23b6a2fedb | abd839892ae33e4ee386bd608dcc5d1b0f312817b9fbab98f9df62ea145855bb |

</details>
