# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 894 | 128 |
| LF 覆盖 | 4426 → 4770 | 654 → 699 |
| LF 新增 / 丢失覆盖 | 359 / 15 | 49 / 4 |
| 聚合输出 | 4426 → 4770 | 654 → 699 |
| 新增 / 丢失输出 | 359 / 15 | 49 / 4 |
| 预测变化样本 | 428 | 59 |
| 类别翻转 | 54 | 6 |
| 投票未变但聚合预测变化 | 14 | 1 |
| LF 冲突 | 133 → 158 | 13 → 21 |
| 概率变化样本 | 4785 | 703 |
| 最大概率差的均值 | 0.037476 | 0.036786 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.88% | 33.92% |
| 全量 Macro-F1 | 46.16% | 48.38% |

验证集：修复 42 · 退化 4 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_play | 24 | 4 |
| lf_scitech_platform_digital | 512 | 73 |
| lf_business_labor_wages | 211 | 38 |
| lf_world_disaster_wire | 69 | 6 |
| lf_business_personal_finance | 86 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 49dc58797b65008aeb149494acdaa9a9f45630ee57fb703a98ca884031a593ad | 72ef936b4048380807048dc986520b547ee694024fee850009451ea5c8fe80f7 |
| results/lf_votes.csv | 70fdfc114f04004ec5abd155d103f51ca9ccdf8f4a1d7db6af5cac34073d5961 | 5c783155dc837fa7821d4db21c356b7c13594ecad189688707a8ca28331a0986 |
| Snorkel/weak_labels.csv | 0a901e0a4cbf9dc7f751a305aff7a15e020946c21ca7f4ae1446016165a33ab2 | 4d8b2c6cd0ca341794053ce7891384132fec7c9696682c41618fe69a46916169 |

</details>
