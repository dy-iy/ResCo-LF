# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 161 | 29 |
| LF 覆盖 | 7438 → 7448 | 941 → 939 |
| LF 新增 / 丢失覆盖 | 13 / 3 | 0 / 2 |
| 聚合输出 | 7438 → 7448 | 941 → 939 |
| 新增 / 丢失输出 | 13 / 3 | 0 / 2 |
| 预测变化样本 | 16 | 2 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 116 → 116 | 23 → 23 |
| 概率变化样本 | 5944 | 745 |
| 最大概率差的均值 | 0.000316 | 0.000880 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.55% | 63.41% |
| 全量 Macro-F1 | 50.82% | 50.76% |

验证集：修复 0 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spare_time_income | 22 | 8 |
| lf_nonscam_operational_task_detail | 139 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6845aa1baf7a778532d97ffcf5d8ca1d988d8700443473e7d399d83e4501853e | eb1d0a37064fde6e90619df2ebc18f940bf9e08f6008ee9ae2e3e904f179c068 |
| results/lf_votes.csv | 9be3e92436c31b593f0d9b231234bfa5fbf18a7d0af620570135c3cbecc41ef7 | 2b3177c3a75913e5001cddcaf9a3b5479febfaea6fe544200c9cebea7e1d9e16 |
| Snorkel/weak_labels.csv | 056ed606eaee307b16d71b7412bf499f1ba6820bf4594602909efebbfdd8908e | bb1a250ca16bf12f0f74e061bd9b36e93c39059ef3634fad5a0e331dde2c38aa |

</details>
