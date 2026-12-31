# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1592 | 230 |
| LF 覆盖 | 2589 → 3784 | 423 → 596 |
| LF 新增 / 丢失覆盖 | 1198 / 3 | 174 / 1 |
| 聚合输出 | 2583 → 3779 | 421 → 596 |
| 新增 / 丢失输出 | 1200 / 4 | 176 / 1 |
| 预测变化样本 | 1204 | 177 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 12 | 3 → 0 |
| 概率变化样本 | 1233 | 178 |
| 最大概率差的均值 | 0.053938 | 0.055452 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.22% | 37.20% |
| 全量 Macro-F1 | 58.04% | 70.53% |

验证集：修复 176 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 4 | 2 |
| lf_review_feedback | 40 | 2 |
| lf_obfuscated_link_cta | 15 | 4 |
| lf_short_lol_reaction | 1030 | 159 |
| lf_product_stance_lexicon | 525 | 64 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2d15ba12fff25f87a20f790112ac6d0a5f401bed0429f87f37ec945565085bc7 | 6f72ee15b7c69e3255328024df9ad80c12615cfdd559a221327d7be76e27c5d2 |
| results/lf_votes.csv | 8f8bd95946ca3fd70f8fb0b136e6f5cf59a35c8c929b4200bd1c35be8fb970e0 | 43cb8af735774616a0127fb3ffd63d2dba5e3334e36aa14e74461551caee3a80 |
| simple_vote/weak_labels.csv | dab3b0ec602334adbad70f8025914964db2e1967689dda2a339cce1ffec269e8 | a1585dc13e699c5a2ab0a28694a14243b98978e5b747eb4cbbbe82be57a7ce28 |

</details>
