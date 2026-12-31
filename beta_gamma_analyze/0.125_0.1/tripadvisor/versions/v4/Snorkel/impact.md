# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1729 | 254 |
| LF 覆盖 | 11261 → 11062 | 1638 → 1611 |
| LF 新增 / 丢失覆盖 | 94 / 293 | 15 / 42 |
| 聚合输出 | 11261 → 11062 | 1638 → 1611 |
| 新增 / 丢失输出 | 94 / 293 | 15 / 42 |
| 预测变化样本 | 506 | 68 |
| 类别翻转 | 119 | 11 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 628 → 710 | 83 → 82 |
| 概率变化样本 | 6852 | 1016 |
| 最大概率差的均值 | 0.021375 | 0.018719 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 84.04% | 82.68% |
| 全量 Macro-F1 | 83.13% | 83.40% |

验证集：修复 15 · 退化 40 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 565 | 82 |
| lf_neg_service_failure | 161 | 28 |
| lf_neg_food_health_lexicon | 169 | 29 |
| lf_neg_core_lexicon_weighted | 572 | 90 |
| lf_neg_noise_comfort_lexicon | 569 | 70 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7bca75dbbbe928aa654acb447053ab878661fc9e41ec799a323bb47b31d56b48 | 852202f349b8f003b374661a23adaa6697d2f54da9b918dba5fa648296db0c2a |
| results/lf_votes.csv | 2b39d5b41d7b4ee6f84508fbf073e3e7ccf792526da1554322eab79878ab26a5 | 5c50723f0aee819b9d1707a6f3f083c423fe4d5b3a3a6625aa622e7fba891ca7 |
| Snorkel/weak_labels.csv | 21928e5d65bf3757e024f3cd30f6dee36be6eaa4732b0ccd278cf10f471f00ed | 4b0aa91e6cb5411667d8181e47be6226e26c8ec5a1d6df9e68fba813721c359c |

</details>
