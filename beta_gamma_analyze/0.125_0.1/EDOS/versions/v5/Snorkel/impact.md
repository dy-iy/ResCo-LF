# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 304 | 64 |
| LF 覆盖 | 2423 → 2627 | 363 → 404 |
| LF 新增 / 丢失覆盖 | 232 / 28 | 48 / 7 |
| 聚合输出 | 2423 → 2627 | 363 → 404 |
| 新增 / 丢失输出 | 232 / 28 | 48 / 7 |
| 预测变化样本 | 262 | 56 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 42 | 1 → 4 |
| 概率变化样本 | 966 | 174 |
| 最大概率差的均值 | 0.001617 | 0.002168 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 14.50% | 16.10% |
| 全量 Macro-F1 | 18.49% | 19.72% |

验证集：修复 35 · 退化 3 · 新增误标 14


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
| Snorkel/metrics.json | 44ec495d38a4098011a79e41a5ea1c1f9ac603a8db9e40c71cd37e15112ef6a0 | d07a6226651e559aed60127d5b37c47d16cb00202cf25388517c8a0f3e2711ac |
| results/lf_votes.csv | 9dfb0b60e8d4b53f14c4d3096b9af30a6b8f389244f8255be16c7c66b7da2fbc | 1fe797951f1a36b18f2c17321ccf7dd26d11245eba5ee34c0f6014e127c163ef |
| Snorkel/weak_labels.csv | a68fa99cf307b5990fe4702e38b4c4fbdf2f6a852d0339953ffca145d42c1109 | a767f577f2db1638c766fbcd58fec6a79b7a763e0223ba1e4734ec73cf505db5 |

</details>
