# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1432 | 194 |
| LF 覆盖 | 2927 → 3371 | 371 → 432 |
| LF 新增 / 丢失覆盖 | 444 / 0 | 62 / 1 |
| 聚合输出 | 2863 → 3284 | 363 → 422 |
| 新增 / 丢失输出 | 455 / 34 | 64 / 5 |
| 预测变化样本 | 490 | 69 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 108 → 143 | 11 → 15 |
| 概率变化样本 | 512 | 71 |
| 最大概率差的均值 | 0.028533 | 0.032394 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.92% | 33.99% |
| 全量 Macro-F1 | 42.94% | 48.39% |

验证集：修复 57 · 退化 3 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 10 | 2 |
| lf_new_pos_emotional_resonance | 294 | 49 |
| lf_new_neg_execution_failure | 643 | 80 |
| lf_new_pos_rave_superlative | 466 | 63 |
| lf_new_neg_lesser_retread | 73 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4012accda693e8a3c38fe1e44b6ed7a9c128626eafe05e20889ad23496e91aa0 | effba69ee8dc181f581d2dc72961b909cfb7154e49977d5ce0452c7404d4f74f |
| results/lf_votes.csv | b912695d89006a8524e49eefd9443b7700052582b3ff4b9307a3a8ed753756d1 | 635496c733a686cea35c20bd5a0deaebd0c4256b551508f92754f0c64fba6273 |
| simple_vote/weak_labels.csv | 59f82a13c288963bc42c9987be8056f42c6250940a134ad76d68760a0894ffc5 | ab3ae811992d6f1afcf2ae45e511a69a0b64a2380f316f429ded7555d9223b75 |

</details>
