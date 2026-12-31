# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 304 | 64 |
| LF 覆盖 | 2423 → 2627 | 363 → 404 |
| LF 新增 / 丢失覆盖 | 232 / 28 | 48 / 7 |
| 聚合输出 | 2409 → 2605 | 363 → 402 |
| 新增 / 丢失输出 | 232 / 36 | 48 / 9 |
| 预测变化样本 | 270 | 58 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 42 | 1 → 4 |
| 概率变化样本 | 285 | 59 |
| 最大概率差的均值 | 0.010042 | 0.014917 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.55% | 17.80% |
| 全量 Macro-F1 | 27.33% | 29.32% |

验证集：修复 27 · 退化 2 · 新增误标 22


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 4 | 4 |
| lf_new_url_neutral_no_slur | 8 | 5 |
| lf_new_emasculation_simile | 24 | 5 |
| lf_new_violence_female_threat | 175 | 39 |
| lf_new_dating_advice_neutral | 98 | 16 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 58a7da84bcaae7ffbd274471814cf1482d633c0e50326bdcb64917d7c043ddd9 | 0423809d9fafb97e0c3aa91514f657f84f9fbcdd82a854f5eb42c7d5f8525703 |
| results/lf_votes.csv | 9dfb0b60e8d4b53f14c4d3096b9af30a6b8f389244f8255be16c7c66b7da2fbc | 1fe797951f1a36b18f2c17321ccf7dd26d11245eba5ee34c0f6014e127c163ef |
| simple_vote/weak_labels.csv | 77b8b67fe2eb9df34182e774b20c683112333922f975039dc5daa23ee4b61dec | df9522dbd725c50de68da2c5089895b16cb31dd3e0510909b50659193b26aaed |

</details>
