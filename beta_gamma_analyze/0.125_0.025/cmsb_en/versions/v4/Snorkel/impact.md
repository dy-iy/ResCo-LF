# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 157 | 22 |
| LF 覆盖 | 554 → 661 | 71 → 90 |
| LF 新增 / 丢失覆盖 | 107 / 0 | 19 / 0 |
| 聚合输出 | 554 → 661 | 71 → 90 |
| 新增 / 丢失输出 | 107 / 0 | 19 / 0 |
| 预测变化样本 | 124 | 21 |
| 类别翻转 | 17 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 7 | 0 → 0 |
| 概率变化样本 | 620 | 87 |
| 最大概率差的均值 | 0.017708 | 0.023689 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.62% | 26.54% |
| 全量 Macro-F1 | 38.10% | 39.36% |

验证集：修复 7 · 退化 2 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_mkr_context | 104 | 14 |
| lf_sexist_apology_dismissal | 33 | 4 |
| lf_nonsexist_meta_sexism_reject | 3 | 2 |
| lf_sexist_negative_trait_generalization | 19 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4787c6500609c3bfcfbbc5e4334e25922abfcd34979f98d2e191cd274922c85e | 49b988cb386e1b7ac7002aa5b99729bd7540aa793319430b6b104033e126dce0 |
| results/lf_votes.csv | 645743c400d0584813f2b97c744a7b485437939302a8585d1328e416cbed2c6f | 81dc74895808e190694d11e8dac355c21282e76ee5b75d66fc927bc989c53bbd |
| Snorkel/weak_labels.csv | 0b90d433a79f2d907860d4df566a08a91c7f04466a90ad392dc9f51e01269453 | 7508df39c60b18f292dccb6d23c557f074e2fdf883c817488a6cc0cc320f054d |

</details>
