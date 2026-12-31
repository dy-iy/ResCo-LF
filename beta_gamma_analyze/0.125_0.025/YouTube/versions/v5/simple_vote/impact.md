# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 110 | 11 |
| LF 覆盖 | 1343 → 1365 | 108 → 112 |
| LF 新增 / 丢失覆盖 | 22 / 0 | 4 / 0 |
| 聚合输出 | 1321 → 1336 | 108 → 111 |
| 新增 / 丢失输出 | 28 / 13 | 4 / 1 |
| 预测变化样本 | 41 | 5 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 24 → 40 | 4 → 5 |
| 概率变化样本 | 45 | 5 |
| 最大概率差的均值 | 0.011566 | 0.020833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 88.33% | 90.83% |
| 全量 Macro-F1 | 93.01% | 94.44% |

验证集：修复 4 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_critical_opinion_no_promo_ham | 11 | 2 |
| lf_repetitive_phrase_spam | 63 | 7 |
| lf_thumbs_watch_year_bait_spam | 36 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c9149652dbe809abe9f5e4f586b5d48c78470aab095be2b0229dd4467b24355e | 15a68f1c707d384a6f0409796604ba6e3fd17d11cf5c479926fb3534e2a07d00 |
| results/lf_votes.csv | 7a69e2a1129add1af5f65d0416d4fd515499c79d90a2319cdefa44a3ff0bd4f5 | f178b1d70b6937adce031a1daedc207e63907cfa178396a05b49779e9067bfe8 |
| simple_vote/weak_labels.csv | c6ed07f628e1874fd753e80eb8dc48e85e91571d38ab269ae80319b305f6422c | 719828cb90030656b30235d87868562ea10191e396681674172a4677411053f4 |

</details>
