# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1992 | 341 |
| LF 覆盖 | 2589 → 4058 | 423 → 679 |
| LF 新增 / 丢失覆盖 | 1470 / 1 | 256 / 0 |
| 聚合输出 | 2583 → 4047 | 421 → 678 |
| 新增 / 丢失输出 | 1471 / 7 | 257 / 0 |
| 预测变化样本 | 1478 | 257 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 17 | 3 → 1 |
| 概率变化样本 | 1510 | 258 |
| 最大概率差的均值 | 0.066050 | 0.080420 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.22% | 42.26% |
| 全量 Macro-F1 | 58.04% | 72.45% |

验证集：修复 257 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_review_feedback | 36 | 2 |
| lf_laughter_banter | 1342 | 221 |
| lf_search_promo_funnel | 75 | 5 |
| lf_obfuscated_domain_link | 8 | 2 |
| lf_car_opinion_rich | 627 | 134 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2d15ba12fff25f87a20f790112ac6d0a5f401bed0429f87f37ec945565085bc7 | 6136f2105a21c8ba6884c8b7ea758b81b376bf234df844a7ebafc76c7740e17c |
| results/lf_votes.csv | 8f8bd95946ca3fd70f8fb0b136e6f5cf59a35c8c929b4200bd1c35be8fb970e0 | 5b258959c752a1c563a8eb358bb39bb463f8daf474a3e17cb08aa72b0150bb77 |
| simple_vote/weak_labels.csv | dab3b0ec602334adbad70f8025914964db2e1967689dda2a339cce1ffec269e8 | a1bd139a8f03f0a7fa38cd7a1ae96d812fc2bd2d7dd326499375c07f7c473409 |

</details>
