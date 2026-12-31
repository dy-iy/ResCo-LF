# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 497 | 46 |
| LF 覆盖 | 864 → 895 | 73 → 83 |
| LF 新增 / 丢失覆盖 | 61 / 30 | 11 / 1 |
| 聚合输出 | 863 → 894 | 72 → 82 |
| 新增 / 丢失输出 | 62 / 31 | 11 / 1 |
| 预测变化样本 | 96 | 12 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 4 | 1 → 4 |
| 概率变化样本 | 98 | 15 |
| 最大概率差的均值 | 0.029508 | 0.058333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 67.50% |
| 全量 Macro-F1 | 72.62% | 80.04% |

验证集：修复 11 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 145 | 18 |
| lf_checkout_imperative_spam | 265 | 18 |
| lf_nostalgia_time_ham | 17 | 6 |
| lf_fan_address_ham | 115 | 18 |
| lf_plea_begging_spam | 97 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | 1e1834ba1e178a70443f5b578545aa8d26ae328202de7c98b6293c144aee2cc2 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 3e1b672377f54ee71486314133f9b71c533671c276917b995dba1fd1514de965 |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | f56fb69ffbae5bdf644bf4fd5a8e9459de5f95cf6c31e9b9ae7f0e00a2ad44ec |

</details>
