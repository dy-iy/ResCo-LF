# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 850 | 63 |
| LF 覆盖 | 930 → 1271 | 82 → 101 |
| LF 新增 / 丢失覆盖 | 341 / 0 | 19 / 0 |
| 聚合输出 | 910 → 1243 | 81 → 98 |
| 新增 / 丢失输出 | 340 / 7 | 19 / 2 |
| 预测变化样本 | 347 | 21 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 21 → 32 | 1 → 3 |
| 概率变化样本 | 349 | 21 |
| 最大概率差的均值 | 0.103104 | 0.087500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.67% | 80.83% |
| 全量 Macro-F1 | 78.84% | 88.92% |

验证集：修复 19 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_multi_promo_cooccurrence | 578 | 35 |
| lf_bare_url_spam | 240 | 9 |
| lf_song_reflection_ham | 97 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 94b65a4b0c01ddf1304bc7919f17c7c6019f19342bab0f01dbeafefc8003a2e0 | fa8fe1c9c466bba1414a2cdc57d3f93f96391057e93ec930df6aba0f2f70cade |
| results/lf_votes.csv | 0e3a47f30cab37a84924132b39ede7b91452822eff6a9af16a690ff6db8fd3cf | 3f352a61316c2762c60b2ba254c13c5cd96ce54ae4312ea7ef0be2c68383e489 |
| simple_vote/weak_labels.csv | 8bfb1c6a35034dc3ba6185c5a9b6658f17f4ca4b45513d5af7f5d7f9724cea66 | ab4002edc44b27aef09063b58984a6cdaae9778d9daeb25841c3df330aa54543 |

</details>
