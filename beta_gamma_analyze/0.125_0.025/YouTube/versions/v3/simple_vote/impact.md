# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 571 | 69 |
| LF 覆盖 | 864 → 1098 | 73 → 99 |
| LF 新增 / 丢失覆盖 | 235 / 1 | 26 / 0 |
| 聚合输出 | 863 → 1078 | 72 → 98 |
| 新增 / 丢失输出 | 236 / 21 | 26 / 0 |
| 预测变化样本 | 258 | 27 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 23 | 1 → 4 |
| 概率变化样本 | 260 | 30 |
| 最大概率差的均值 | 0.077007 | 0.125000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 80.00% |
| 全量 Macro-F1 | 72.62% | 87.39% |

验证集：修复 26 · 退化 0 · 新增误标 1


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
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | d41e20a006f8c1574182aa40617386f38489da59f3c89b57e6c97afc8e6d4aee |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 0aad79da77a83c8821c0f2eb7a93e548f3e1e5a227a64a3dd185f717f446de52 |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | c9b0dd6e672ee915d4bb0c8779620639420df20070f9bf3a7e354d536af88410 |

</details>
