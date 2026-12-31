# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 122 | 19 |
| LF 覆盖 | 864 → 930 | 73 → 82 |
| LF 新增 / 丢失覆盖 | 66 / 0 | 9 / 0 |
| 聚合输出 | 863 → 910 | 72 → 81 |
| 新增 / 丢失输出 | 67 / 20 | 9 / 0 |
| 预测变化样本 | 88 | 10 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 21 | 1 → 1 |
| 概率变化样本 | 88 | 10 |
| 最大概率差的均值 | 0.026196 | 0.045833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 66.67% |
| 全量 Macro-F1 | 72.62% | 78.84% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_short_fan_casual_ham | 89 | 12 |
| lf_comment_upvote_plea_spam | 32 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | 94b65a4b0c01ddf1304bc7919f17c7c6019f19342bab0f01dbeafefc8003a2e0 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 0e3a47f30cab37a84924132b39ede7b91452822eff6a9af16a690ff6db8fd3cf |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | 8bfb1c6a35034dc3ba6185c5a9b6658f17f4ca4b45513d5af7f5d7f9724cea66 |

</details>
