# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 571 | 69 |
| LF 覆盖 | 864 → 1098 | 73 → 99 |
| LF 新增 / 丢失覆盖 | 235 / 1 | 26 / 0 |
| 聚合输出 | 864 → 1098 | 73 → 99 |
| 新增 / 丢失输出 | 235 / 1 | 26 / 0 |
| 预测变化样本 | 243 | 28 |
| 类别翻转 | 7 | 2 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 1 → 23 | 1 → 4 |
| 概率变化样本 | 998 | 82 |
| 最大概率差的均值 | 0.084084 | 0.136871 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 80.00% |
| 全量 Macro-F1 | 71.28% | 87.02% |

验证集：修复 27 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 7 | 1 |
| lf_short_nonpromo_ham | 315 | 48 |
| lf_checkout_cta_shout_spam | 175 | 13 |
| lf_comment_begging_spam | 63 | 8 |
| lf_nostalgia_song_balance_ham | 34 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | 28fa84eba0119afec0134959482ac9c51956418a6a368a4833b85a89608a6be2 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 0aad79da77a83c8821c0f2eb7a93e548f3e1e5a227a64a3dd185f717f446de52 |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | 7248ee09833836bb4e4399fc339a149fb337b8029d37ddeb5337a0cbd1dda373 |

</details>
