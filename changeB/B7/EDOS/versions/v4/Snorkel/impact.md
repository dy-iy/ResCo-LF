# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 2111 | 325 |
| LF 覆盖 | 2415 → 4286 | 341 → 633 |
| LF 新增 / 丢失覆盖 | 1882 / 11 | 295 / 3 |
| 聚合输出 | 2415 → 4286 | 341 → 633 |
| 新增 / 丢失输出 | 1882 / 11 | 295 / 3 |
| 预测变化样本 | 2660 | 392 |
| 类别翻转 | 767 | 94 |
| 投票未变但聚合预测变化 | 735 | 89 |
| LF 冲突 | 7 → 38 | 1 → 3 |
| 概率变化样本 | 4297 | 636 |
| 最大概率差的均值 | 0.045422 | 0.048543 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.20% | 28.40% |
| 全量 Macro-F1 | 19.46% | 43.80% |

验证集：修复 331 · 退化 7 · 新增误标 58


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_gender_roles | 3 | 0 |
| lf_not_sexist_url_gender_no_insult | 11 | 4 |
| lf_ns_profanity_no_gender_target | 1897 | 288 |
| lf_sx_women_commodity_cynicism | 105 | 13 |
| lf_sx_all_women_negative_pred | 54 | 16 |
| lf_ns_first_person_female | 72 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e43a4f1b5331c8e64f4b034b46a2e0c79342e71bc6b298facc8f8da25c6672d | f6d36cf32deb41cf6d0c42d26535d64e18e89a345d03c403c7d447e0927acd9e |
| results/lf_votes.csv | f62f5535a4a2e71de482558ac9b9fe5413dab18b9cd1459e8b15d75e90bc2992 | 4737bc10a78d54910c99db3f44c7557c2ffc2213484658d6463bbc8820278dd8 |
| Snorkel/weak_labels.csv | ed08f34a46fe6b26b4f4b6dcebe80e4724bdb04bd382d3262eee1cf9fd7b0842 | 4232670acf7eaba439dabf4ebe42e56d2273b51992722103169d4a546286da60 |

</details>
