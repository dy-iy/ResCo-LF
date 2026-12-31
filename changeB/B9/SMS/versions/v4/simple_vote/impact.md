# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2032 | 206 |
| LF 覆盖 | 2403 → 3220 | 271 → 363 |
| LF 新增 / 丢失覆盖 | 817 / 0 | 92 / 0 |
| 聚合输出 | 2390 → 3209 | 270 → 363 |
| 新增 / 丢失输出 | 820 / 1 | 93 / 0 |
| 预测变化样本 | 821 | 93 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 21 | 1 → 1 |
| 概率变化样本 | 821 | 93 |
| 最大概率差的均值 | 0.089587 | 0.092333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.80% | 72.20% |
| 全量 Macro-F1 | 78.76% | 88.10% |

验证集：修复 92 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_smalltalk_lexicon | 1351 | 126 |
| lf_spam_premium_chatline | 35 | 5 |
| lf_ham_social_event_chat | 396 | 46 |
| lf_ham_first_person_narrative | 910 | 89 |
| lf_ham_reflective_feeling | 311 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a7c2495fe43522a2c78bbf49899e9b4f6dee211e44b5cfa86749b413859bb69f | 6896f66e8c05fefdd5ba9563249c017fd281ca7948ffcfdb8bbd5f51d713137c |
| results/lf_votes.csv | ad5606b06f32f3c74e540fce6dff06294fe321b9cb1d6367ff6a24967446c110 | cd3df10ad2b520129e60f48a103d96fd74aefc5eaec126aed94592b84d4c30f3 |
| simple_vote/weak_labels.csv | 529caeda9c4705181bafb3d8c8404bf7c19eb542946dad35a91e472a4e0f3316 | 9d4528cdc77b4560aca4c88be5985471e79493aa613431d68098f4011da4b4e4 |

</details>
