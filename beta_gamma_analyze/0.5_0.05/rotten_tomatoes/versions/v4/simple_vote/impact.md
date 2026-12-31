# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 752 | 111 |
| LF 覆盖 | 3028 → 3104 | 367 → 381 |
| LF 新增 / 丢失覆盖 | 197 / 121 | 34 / 20 |
| 聚合输出 | 2956 → 3035 | 360 → 371 |
| 新增 / 丢失输出 | 221 / 142 | 32 / 21 |
| 预测变化样本 | 366 | 53 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 102 → 110 | 12 → 13 |
| 概率变化样本 | 380 | 57 |
| 最大概率差的均值 | 0.021327 | 0.025634 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.89% | 29.67% |
| 全量 Macro-F1 | 40.55% | 43.10% |

验证集：修复 26 · 退化 7 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_critical_pan | 37 | 8 |
| lf_pos_lexicon_balance | 314 | 56 |
| lf_neg_uninspired_lexicon | 249 | 28 |
| lf_pos_comparative_praise | 105 | 18 |
| lf_neg_craft_critique | 87 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f5bcc438b5e00d57fbb5d2e956bacf1ee51da4be3ec61c7f799b42979cee1b2d | c082c93f18534cb53495b688bcf1cfc7db9a270d146b747916d0d31fe6b6c7af |
| results/lf_votes.csv | 35ff9ea0fdfdd69b5a3507c643e4288c39f0825329e8b09b3a4c4a6418dd3b12 | 32a18336a8d7b2773d0374b60c0c87f2e734e3af7a3dff1e35ce2e71597c80b6 |
| simple_vote/weak_labels.csv | 18ab0f7b8775be4f48569e9f76403f84ff4f8353553433e9dd2d079ff879f464 | eef9d33050f414fedc1fce9292a3ac30d2ebb8dffef0a3641cb526a71f335f1c |

</details>
