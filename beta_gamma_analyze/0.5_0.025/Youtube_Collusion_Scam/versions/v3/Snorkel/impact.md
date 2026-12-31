# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 759 | 226 |
| LF 覆盖 | 556 → 872 | 183 → 257 |
| LF 新增 / 丢失覆盖 | 316 / 0 | 74 / 0 |
| 聚合输出 | 556 → 872 | 183 → 257 |
| 新增 / 丢失输出 | 316 / 0 | 74 / 0 |
| 预测变化样本 | 318 | 75 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 108 | 2 → 29 |
| 概率变化样本 | 670 | 189 |
| 最大概率差的均值 | 0.108414 | 0.122984 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 80.52% |
| 全量 Macro-F1 | 73.46% | 88.29% |

验证集：修复 69 · 退化 0 · 新增误标 6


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
| Snorkel/metrics.json | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be | 093bf1906441cb773442de48e408278db22a2fe78e3806bb3dbbe8b4d30ce0d0 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | ef6dd8c50d045b0ae6ccfdcfc8dbb639ecb45bf5e075482d2c86ccd7de3d0644 |
| Snorkel/weak_labels.csv | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 | c498b331cf090147aef8a882a527b28051c6e2b0ba071617a71cd848eb54a5cd |

</details>
