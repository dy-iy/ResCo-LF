# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 759 | 226 |
| LF 覆盖 | 556 → 872 | 183 → 257 |
| LF 新增 / 丢失覆盖 | 316 / 0 | 74 / 0 |
| 聚合输出 | 554 → 830 | 182 → 250 |
| 新增 / 丢失输出 | 293 / 17 | 73 / 5 |
| 预测变化样本 | 311 | 79 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 108 | 2 → 29 |
| 概率变化样本 | 362 | 95 |
| 最大概率差的均值 | 0.130156 | 0.135200 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.79% | 79.87% |
| 全量 Macro-F1 | 73.21% | 88.58% |

验证集：修复 70 · 退化 2 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lexicon_collab_investment_push | 551 | 148 |
| lf_plain_crypto_forum_balance | 183 | 75 |
| lf_argumentative_nonpitch | 77 | 32 |
| lf_ordinary_market_qa_no_pitch | 166 | 55 |
| lf_multi_voice_platform_pitch | 214 | 81 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d | 377aa78fceed6a8729bfbafe79b15af6fe84cd77ff74da3d1de6dfd9d7ddbcee |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | ef6dd8c50d045b0ae6ccfdcfc8dbb639ecb45bf5e075482d2c86ccd7de3d0644 |
| simple_vote/weak_labels.csv | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f | 43cd11bf915eaf4bd945b732d6537a4532f698d738e58472ac3f568aef6dfbfc |

</details>
