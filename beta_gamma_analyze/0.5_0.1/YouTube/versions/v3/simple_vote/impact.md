# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 863 | 68 |
| LF 覆盖 | 864 → 1223 | 73 → 97 |
| LF 新增 / 丢失覆盖 | 362 / 3 | 25 / 1 |
| 聚合输出 | 863 → 1213 | 72 → 96 |
| 新增 / 丢失输出 | 363 / 13 | 25 / 1 |
| 预测变化样本 | 376 | 26 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 11 | 1 → 4 |
| 概率变化样本 | 376 | 29 |
| 最大概率差的均值 | 0.111309 | 0.116667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 79.17% |
| 全量 Macro-F1 | 72.62% | 87.65% |

验证集：修复 25 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 12 | 1 |
| lf_short_neutral_comment_ham | 270 | 34 |
| lf_checkout_spam | 417 | 26 |
| lf_years_nostalgia_ham | 22 | 6 |
| lf_link_only_promo_spam | 195 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | 5e5b64df1f8ebe280b4655805f0854eb6081d3379386167f0132a98361e001ad |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | bce0e30ab86495c2aaf1bb5bc0cf845a69bd2508a01dd82c0c092fdbbc3bdfec |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | 3359b24a63b850e17435c8e9117860360d0339225bc85cc64f5f8521426e3b30 |

</details>
