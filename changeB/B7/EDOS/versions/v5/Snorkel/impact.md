# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 2518 | 377 |
| LF 覆盖 | 4286 → 5492 | 633 → 803 |
| LF 新增 / 丢失覆盖 | 1248 / 42 | 178 / 8 |
| 聚合输出 | 4286 → 5492 | 633 → 803 |
| 新增 / 丢失输出 | 1248 / 42 | 178 / 8 |
| 预测变化样本 | 2128 | 286 |
| 类别翻转 | 838 | 100 |
| 投票未变但聚合预测变化 | 799 | 93 |
| LF 冲突 | 38 → 66 | 3 → 9 |
| 概率变化样本 | 5534 | 811 |
| 最大概率差的均值 | 0.073731 | 0.075997 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.40% | 31.65% |
| 全量 Macro-F1 | 43.80% | 35.44% |

验证集：修复 161 · 退化 96 · 新增误标 117


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ns_profanity_no_gender_target | 54 | 9 |
| lf_ns_political_news_no_insult | 2368 | 349 |
| lf_ns_supportive_short_conversation | 106 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f6d36cf32deb41cf6d0c42d26535d64e18e89a345d03c403c7d447e0927acd9e | 8e312a44f641fe846b5a47c9fe2549ec0da9a58784bd0493ec6326b8735a986c |
| results/lf_votes.csv | 4737bc10a78d54910c99db3f44c7557c2ffc2213484658d6463bbc8820278dd8 | 61f5cb94065860bdf6b8b5efd3a64a5b4b876fae9db1bd7709f20a0f1d27de2a |
| Snorkel/weak_labels.csv | 4232670acf7eaba439dabf4ebe42e56d2273b51992722103169d4a546286da60 | 28ab786d8c7fe60187a7b560b0b9af28491ea3dd94b49ebb00fa3712e256b03a |

</details>
