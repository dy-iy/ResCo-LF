# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 212 | 17 |
| LF 覆盖 | 864 → 913 | 73 → 80 |
| LF 新增 / 丢失覆盖 | 49 / 0 | 7 / 0 |
| 聚合输出 | 863 → 910 | 72 → 79 |
| 新增 / 丢失输出 | 50 / 3 | 7 / 0 |
| 预测变化样本 | 54 | 8 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 4 | 1 → 1 |
| 概率变化样本 | 54 | 8 |
| 最大概率差的均值 | 0.016113 | 0.037500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 65.00% |
| 全量 Macro-F1 | 72.62% | 78.38% |

验证集：修复 8 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_checkout_imperative_promo | 181 | 12 |
| lf_engagement_begging_plea | 33 | 6 |
| lf_greeting_interjection_ham | 3 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | fe06869b191d2ae33b7e53d09895d4ee5809c722fe2096ddf166b69ef36da511 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 4f24c9bd31fda24187d00120dbb63fbbe142b3288d3cf5517ea9e6bede5e6843 |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | f89967bba689200aaba9469ce3f10e8e72eb214258c9c0862f02be8d8cb0656c |

</details>
