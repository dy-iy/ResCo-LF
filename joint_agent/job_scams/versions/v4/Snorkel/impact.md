# v2 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 286 | 46 |
| LF 覆盖 | 7438 → 7481 | 941 → 943 |
| LF 新增 / 丢失覆盖 | 48 / 5 | 4 / 2 |
| 聚合输出 | 7438 → 7481 | 941 → 943 |
| 新增 / 丢失输出 | 48 / 5 | 4 / 2 |
| 预测变化样本 | 53 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 116 → 136 | 23 → 25 |
| 概率变化样本 | 5982 | 749 |
| 最大概率差的均值 | 0.001697 | 0.002294 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.55% | 63.62% |
| 全量 Macro-F1 | 50.82% | 53.29% |

验证集：修复 3 · 退化 2 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spare_time_income | 24 | 8 |
| lf_scam_application_redirect_link | 49 | 5 |
| lf_nonscam_local_role_template | 213 | 33 |
| lf_scam_apply_instruction_anomaly | 18 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6845aa1baf7a778532d97ffcf5d8ca1d988d8700443473e7d399d83e4501853e | c45945310c5f5d2d3c6d6db50b69202049f9dac452c534f773314f61c91d1bbf |
| results/lf_votes.csv | 9be3e92436c31b593f0d9b231234bfa5fbf18a7d0af620570135c3cbecc41ef7 | 896dec841d97bda6b7492ab2cd4cf5659ce501e6ee5bd9c2c03e29bda1f696b6 |
| Snorkel/weak_labels.csv | 056ed606eaee307b16d71b7412bf499f1ba6820bf4594602909efebbfdd8908e | 84a1838fec5f7a913cfb5642c6fc7fa85b044d50c93ca0fbaa0a0b0f98bbd0d8 |

</details>
