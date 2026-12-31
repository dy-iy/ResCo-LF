# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1835 | 256 |
| LF 覆盖 | 3913 → 4504 | 555 → 641 |
| LF 新增 / 丢失覆盖 | 591 / 0 | 86 / 0 |
| 聚合输出 | 3913 → 4504 | 555 → 641 |
| 新增 / 丢失输出 | 591 / 0 | 86 / 0 |
| 预测变化样本 | 624 | 92 |
| 类别翻转 | 33 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 59 → 82 | 4 → 5 |
| 概率变化样本 | 1203 | 235 |
| 最大概率差的均值 | 0.004406 | 0.005337 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.58% | 38.95% |
| 全量 Macro-F1 | 40.90% | 54.51% |

验证集：修复 87 · 退化 1 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_shortlink_bait | 176 | 15 |
| lf_website_purchase_solicit | 34 | 7 |
| lf_no_promo_topic_talk | 1045 | 156 |
| lf_disagreement_correction | 313 | 56 |
| lf_evaluative_contrast_balance | 626 | 71 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 236d40ad7cd34fbb5e47778c1243dab704ec502124dd7242b8873dd416bf8cae | 0a301d11716dbff9378157e3cb2bd416ef7757bf4ff137ebd05808fb89461af0 |
| results/lf_votes.csv | ec7aba550d1e3c146e1d5dae204ba306afa65b593b3f201e663eed25d0b72293 | daaf80c0af9799f7ef3712802792cd706c48c1640aa263ca29a6e2104a2b32a5 |
| Snorkel/weak_labels.csv | e847258523a251b0554b38b649ddf4656f4a7ea88bbf99b0e4665ead222bea41 | f621744ec0b8fdc524f343736638636321986ac4f813a0bc4bc3f90f7de848ae |

</details>
