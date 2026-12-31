# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1586 | 201 |
| LF 覆盖 | 5716 → 6217 | 826 → 893 |
| LF 新增 / 丢失覆盖 | 504 / 3 | 73 / 6 |
| 聚合输出 | 5716 → 6217 | 826 → 893 |
| 新增 / 丢失输出 | 504 / 3 | 73 / 6 |
| 预测变化样本 | 544 | 82 |
| 类别翻转 | 37 | 3 |
| 投票未变但聚合预测变化 | 11 | 2 |
| LF 冲突 | 245 → 361 | 39 → 49 |
| 概率变化样本 | 4933 | 714 |
| 最大概率差的均值 | 0.047637 | 0.048444 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.10% | 43.53% |
| 全量 Macro-F1 | 54.39% | 59.05% |

验证集：修复 67 · 退化 3 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_events | 16 | 8 |
| lf_world_intl_affairs_lex | 758 | 91 |
| lf_sci_earth_study_lex | 604 | 78 |
| lf_world_rights_detention_lex | 60 | 8 |
| lf_business_consumer_retail_lex | 192 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b6f4edcc0d9b366571d9bb07d99a6d115e0329889c437c154cf2ade4849ed8f1 | 2a9f12c97ecccf4d28b7dc219056521ecad52ce64526e7a0ce34a40b13d536ab |
| results/lf_votes.csv | 8b31fad6f2c7feee179e4e113c18c1e0907916cf478c67952e7676ffb69cf9ef | 0171dc954c314087cbcb72c662e220bcc3886e5e8757e71e0d30dc3f17d65a34 |
| Snorkel/weak_labels.csv | cfc12d2fcd8240f33293e24ce7198be3ea5ba034d50371f091d9d5ac2f420c53 | 38a89dbe033f2edf410b0a1a0729380d9206e6aa62e026c33df3db57cc67ce2d |

</details>
