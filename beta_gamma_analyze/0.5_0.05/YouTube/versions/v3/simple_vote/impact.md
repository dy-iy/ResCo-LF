# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 318 | 45 |
| LF 覆盖 | 864 → 1007 | 73 → 83 |
| LF 新增 / 丢失覆盖 | 143 / 0 | 10 / 0 |
| 聚合输出 | 863 → 992 | 72 → 82 |
| 新增 / 丢失输出 | 144 / 15 | 10 / 0 |
| 预测变化样本 | 160 | 11 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 21 | 1 → 4 |
| 概率变化样本 | 165 | 14 |
| 最大概率差的均值 | 0.048537 | 0.058333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 67.50% |
| 全量 Macro-F1 | 72.62% | 79.56% |

验证集：修复 11 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_short_nonpromo_reaction_ham | 162 | 33 |
| lf_comment_plea_spam | 33 | 7 |
| lf_nostalgia_timeframe_ham | 7 | 5 |
| lf_bare_short_link_spam | 121 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | d5191a7aebd1c98bef1050cf09adbe3f3f8c74fb82afcffa33a2101e5bac805c |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | ef99e3ddb59ef4d8a406dac572d54a88baecd43339f0e6c4af801845aba2aecf |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | a6dd29b4ebbce8818f13953f17479493904c41b0d5d3bae92c367ef8f9e3d9f1 |

</details>
