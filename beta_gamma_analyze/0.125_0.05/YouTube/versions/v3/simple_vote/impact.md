# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 503 | 42 |
| LF 覆盖 | 864 → 1128 | 73 → 89 |
| LF 新增 / 丢失覆盖 | 264 / 0 | 16 / 0 |
| 聚合输出 | 863 → 1111 | 72 → 87 |
| 新增 / 丢失输出 | 264 / 16 | 16 / 1 |
| 预测变化样本 | 280 | 17 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 23 | 1 → 2 |
| 概率变化样本 | 286 | 17 |
| 最大概率差的均值 | 0.084174 | 0.070833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 71.67% |
| 全量 Macro-F1 | 72.62% | 82.22% |

验证集：修复 16 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_chant_or_name_ham | 215 | 28 |
| lf_song_age_nostalgia | 16 | 3 |
| lf_follow_subscribe_plea | 156 | 7 |
| lf_comment_vote_begging | 29 | 4 |
| lf_link_only_promo | 96 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | 48dd2242e2d9c5c5827fa254dc058534612ec9505d8baac30907aec1ccc9e827 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | cc3f6285c7477161748a8428fd0fd64a77dcf253a665541602ae6a7bafe8313e |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | 40544b0eb978b59a4b4e8183eb00c9a99f33eceb54a5bbea8154e655614946cd |

</details>
