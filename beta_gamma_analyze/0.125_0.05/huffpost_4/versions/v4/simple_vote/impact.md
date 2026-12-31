# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1177 | 192 |
| LF 覆盖 | 4927 → 5292 | 714 → 776 |
| LF 新增 / 丢失覆盖 | 390 / 25 | 71 / 9 |
| 聚合输出 | 4815 → 5173 | 701 → 761 |
| 新增 / 丢失输出 | 413 / 55 | 75 / 15 |
| 预测变化样本 | 481 | 92 |
| 类别翻转 | 13 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 151 → 176 | 21 → 24 |
| 概率变化样本 | 498 | 96 |
| 最大概率差的均值 | 0.026542 | 0.035758 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.35% | 37.31% |
| 全量 Macro-F1 | 49.63% | 52.93% |

验证集：修复 64 · 退化 9 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_workplace_lex | 176 | 30 |
| lf_new_tech_platform_lex | 517 | 80 |
| lf_new_world_rights_lex | 294 | 49 |
| lf_new_sports_media_lex | 127 | 21 |
| lf_new_business_advice_struct | 88 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ad473cdba744d7a4ec7cd318e8ee80a1c38dfccb998c754b4dd6cd8fb5eec269 | a9eecd3f0d4503b9b9e08125534fb8606af59de885f73039d392bea0ad8f9e56 |
| results/lf_votes.csv | 2b3936270619ede20e324d9abae495e046121bb8fcdfa96e1420d9072d91b9da | 8df40fc5098d0153e85909ca6ffa4ccef8973e3c22239b76504443b582dc11cf |
| simple_vote/weak_labels.csv | d423b4d3445dcf0c4bd0c03825dae73396bb2661d8b3855ee9d3be0531f7fc54 | fcb63195440fec3b2a2fdf4d60b84edc385f96bbdd873ed20908c00adcee2401 |

</details>
