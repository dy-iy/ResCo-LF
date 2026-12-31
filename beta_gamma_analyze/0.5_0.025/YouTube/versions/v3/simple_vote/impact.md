# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 482 | 56 |
| LF 覆盖 | 864 → 1000 | 73 → 92 |
| LF 新增 / 丢失覆盖 | 136 / 0 | 19 / 0 |
| 聚合输出 | 863 → 980 | 72 → 91 |
| 新增 / 丢失输出 | 137 / 20 | 19 / 0 |
| 预测变化样本 | 158 | 20 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 22 | 1 → 1 |
| 概率变化样本 | 159 | 20 |
| 最大概率差的均值 | 0.047153 | 0.087500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 75.00% |
| 全量 Macro-F1 | 72.62% | 84.29% |

验证集：修复 20 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 7 | 1 |
| lf_short_clean_exclamation_ham | 269 | 39 |
| lf_social_join_promo | 178 | 11 |
| lf_nostalgia_time_song | 11 | 3 |
| lf_like_begging_spam | 28 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | 59da118124338a5b1b163c53e6a613eb42b68589929c5af1436b9cd2b11d4e02 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | e9bedc2f50039de43a4e620de8d437e0c0cbff40d23bd8cd423755a2ba5b318e |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | a27c90247ca00d82023c852dcd8f112a5af29a47334e4854fb94583740062766 |

</details>
