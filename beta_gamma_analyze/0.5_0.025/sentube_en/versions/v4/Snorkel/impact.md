# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 502 | 50 |
| LF 覆盖 | 6452 → 6496 | 921 → 923 |
| LF 新增 / 丢失覆盖 | 47 / 3 | 3 / 1 |
| 聚合输出 | 6452 → 6496 | 921 → 923 |
| 新增 / 丢失输出 | 47 / 3 | 3 / 1 |
| 预测变化样本 | 68 | 7 |
| 类别翻转 | 18 | 3 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 44 → 12 | 4 → 1 |
| 概率变化样本 | 1765 | 223 |
| 最大概率差的均值 | 0.001650 | 0.001605 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.30% | 56.62% |
| 全量 Macro-F1 | 56.00% | 61.68% |

验证集：修复 6 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_review_feedback | 34 | 2 |
| lf_embedded_gadget_domain | 122 | 8 |
| lf_reasoned_long_commentary | 233 | 25 |
| lf_evaluative_contrast_comment | 165 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cec62efe25356ad66b0008db2694ef5209980728ed530eba678a89fb408fd1a3 | cee463d80a969ba00d90e1dd66d82c8a6455ed92a7f8a987d1e7d39f8fd096e6 |
| results/lf_votes.csv | a85b5ad76e798f00756bdc87ea7e685e096b61e714d5912198db65e32931ecad | 641d19f25f829e0f98ffcb8d23d985e014e16207b9f45e9e92f74be388dbba95 |
| Snorkel/weak_labels.csv | a4fb71a436f6379afb8b6e00541af22852a6bf7f40ab8c63fa84df9db7277d37 | de95dfc37bc12bb06763d86eaeaf79b4253c1fc59fd29e6538594c76263c8ae2 |

</details>
