# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 6624 | 849 |
| LF 覆盖 | 18907 → 19284 | 2434 → 2477 |
| LF 新增 / 丢失覆盖 | 878 / 501 | 113 / 70 |
| 聚合输出 | 18907 → 19284 | 2434 → 2477 |
| 新增 / 丢失输出 | 878 / 501 | 113 / 70 |
| 预测变化样本 | 2073 | 285 |
| 类别翻转 | 694 | 102 |
| 投票未变但聚合预测变化 | 55 | 1 |
| LF 冲突 | 1783 → 1736 | 232 → 207 |
| 概率变化样本 | 12782 | 1600 |
| 最大概率差的均值 | 0.058249 | 0.063125 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.84% | 57.58% |
| 全量 Macro-F1 | 63.63% | 68.70% |

验证集：修复 194 · 退化 52 · 新增误标 21


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_end_lexicon | 2843 | 384 |
| lf_neg_narrative_evidence | 2074 | 263 |
| lf_neg_praise_then_pivot | 808 | 98 |
| lf_pos_value_deal | 1402 | 166 |
| lf_neg_wait_service_failure | 768 | 99 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9594588d05efc79e6ccb90d7c0614b96bf8833229581d7cfac7e9573e320d770 | 226311cc8a2b06dcb741174a72f7d28767660511ecfd99524e30a55e548c451c |
| results/lf_votes.csv | 6e8abf5882bafc9306d0177eca0eebf6c2b7df04260311e563b427271f891afb | 73fc7173cef60a043a1604a88c33cfdfe9e06b9f9cc169042f46cd4666ed5994 |
| Snorkel/weak_labels.csv | 5f2a50d5912e7f1b84551b7ac309839dfd1a3c7d4b7b33befdcaee034e2580f9 | bbb0cc45a596fdf7fac80da0393746f6ec3cbfc209d37b62475dd5be729bef58 |

</details>
