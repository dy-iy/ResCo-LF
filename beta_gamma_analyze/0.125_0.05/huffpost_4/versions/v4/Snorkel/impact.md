# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1177 | 192 |
| LF 覆盖 | 4927 → 5292 | 714 → 776 |
| LF 新增 / 丢失覆盖 | 390 / 25 | 71 / 9 |
| 聚合输出 | 4927 → 5292 | 714 → 776 |
| 新增 / 丢失输出 | 390 / 25 | 71 / 9 |
| 预测变化样本 | 472 | 89 |
| 类别翻转 | 57 | 9 |
| 投票未变但聚合预测变化 | 18 | 3 |
| LF 冲突 | 151 → 176 | 21 → 24 |
| 概率变化样本 | 5312 | 785 |
| 最大概率差的均值 | 0.045758 | 0.050833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.73% | 37.63% |
| 全量 Macro-F1 | 49.85% | 53.07% |

验证集：修复 65 · 退化 11 · 新增误标 15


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
| Snorkel/metrics.json | 9a32336c271767c75b78c2e830bd03114a7c03f8cde4cf21a30f9c5ea903fc24 | 3e0a19cd7b7ce4888ba8b7f4bd599e3eb713c23b1259437e0e84f2aeafed68ac |
| results/lf_votes.csv | 2b3936270619ede20e324d9abae495e046121bb8fcdfa96e1420d9072d91b9da | 8df40fc5098d0153e85909ca6ffa4ccef8973e3c22239b76504443b582dc11cf |
| Snorkel/weak_labels.csv | c8909b0d0a07dfb38901d5d2ef6c73f276ac632876a4f71ea581ac45b24c1b01 | 1adae54462780d3cd73153b59e7ee66ff0caf251d0abfc46238d52fa77be22ff |

</details>
