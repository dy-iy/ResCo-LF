# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 81 | 15 |
| LF 覆盖 | 1271 → 1284 | 101 → 106 |
| LF 新增 / 丢失覆盖 | 13 / 0 | 5 / 0 |
| 聚合输出 | 1271 → 1284 | 101 → 106 |
| 新增 / 丢失输出 | 13 / 0 | 5 / 0 |
| 预测变化样本 | 13 | 6 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 32 → 36 | 3 → 3 |
| 概率变化样本 | 570 | 54 |
| 最大概率差的均值 | 0.003272 | 0.022916 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.17% | 83.33% |
| 全量 Macro-F1 | 85.95% | 88.44% |

验证集：修复 5 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nostalgia_time_reflection_ham | 42 | 5 |
| lf_long_commercial_pitch_lex | 39 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cfec47a1473e450ef2a0edcd13444dd68478622b19d278aeeff8612d2888cf92 | f789c0dfc62f4e56612d4603b8be96ee37c50fe8eefd32774a41700dfb0d7de5 |
| results/lf_votes.csv | 3f352a61316c2762c60b2ba254c13c5cd96ce54ae4312ea7ef0be2c68383e489 | e81f558216c1d5e6db20037d92a2890cd4b86155ea88d7691a80092b3c5047b8 |
| Snorkel/weak_labels.csv | 34fb9e449d0214830a69f7f31c47f5b09c9aae953ff47e1cd536b0a8302af1cb | a2d10b58448d2556a3c42bb831538c5f95209e4491bd345e073ccdd6af13114d |

</details>
