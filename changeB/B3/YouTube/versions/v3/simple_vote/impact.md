# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 225 | 23 |
| LF 覆盖 | 861 → 967 | 71 → 83 |
| LF 新增 / 丢失覆盖 | 106 / 0 | 12 / 0 |
| 聚合输出 | 860 → 952 | 70 → 82 |
| 新增 / 丢失输出 | 101 / 9 | 12 / 0 |
| 预测变化样本 | 110 | 12 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 18 | 1 → 1 |
| 概率变化样本 | 113 | 12 |
| 最大概率差的均值 | 0.033215 | 0.050000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.67% | 66.67% |
| 全量 Macro-F1 | 71.42% | 78.85% |

验证集：修复 12 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_long_audience_pitch_spam | 167 | 14 |
| lf_emotion_share_ham | 32 | 5 |
| lf_nostalgia_time_ham | 37 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0ab8593c89cf59f9ee2054191a26f8a0e245d5ffbfa5702faa1f95787077f022 | 519ff4a78a7d08622d920a523873a593c22c867b33d92a9d9c85eda7028ffd82 |
| results/lf_votes.csv | 50f087e838435d1241cd920bd3020a2f0a4fc2ec43a5dd269f1ba1221fed1211 | 3dd3ad01674c82a0df971c8d1cfe74db3c6de7f8d96718469914d71c7eb1f77d |
| simple_vote/weak_labels.csv | 30ca857d16b49adc00aa7db5779c2a8ba7ac48916794e0fd0e07f1d9fb3aaf29 | 173e2d496428bfb61ad7dac02b5de5ac16d105264ce60a0a3e7ea7b4ce51670c |

</details>
