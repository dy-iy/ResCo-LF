# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 612 | 65 |
| LF 覆盖 | 864 → 1118 | 73 → 94 |
| LF 新增 / 丢失覆盖 | 255 / 1 | 22 / 1 |
| 聚合输出 | 863 → 1116 | 72 → 93 |
| 新增 / 丢失输出 | 256 / 3 | 22 / 1 |
| 预测变化样本 | 259 | 23 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 3 | 1 → 1 |
| 概率变化样本 | 259 | 23 |
| 最大概率差的均值 | 0.076611 | 0.095833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 74.17% |
| 全量 Macro-F1 | 72.62% | 82.72% |

验证集：修复 19 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_short_nonpromo_utterance_ham | 367 | 44 |
| lf_checkout_directive_nolink | 204 | 13 |
| lf_song_age_nostalgia_ham | 26 | 3 |
| lf_beggar_thumbup_spam | 20 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | 79e1ab7d0a2dd877ec6f0076c7b0ed590c46673bd0685924afd6166ae80762f6 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | ed00e02e12b178bef46ca30d6c3f14e138f20c1f76f912caf63f5b5a1e2c08af |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | 544b56d6e86f7eaa74a1ea0187474094ec56524ea0613acc7d26c2acd0887be7 |

</details>
