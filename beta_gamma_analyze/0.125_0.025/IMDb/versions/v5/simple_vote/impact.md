# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 3264 | 422 |
| LF 覆盖 | 13385 → 13706 | 1693 → 1733 |
| LF 新增 / 丢失覆盖 | 404 / 83 | 49 / 9 |
| 聚合输出 | 12977 → 13251 | 1636 → 1683 |
| 新增 / 丢失输出 | 530 / 256 | 72 / 25 |
| 预测变化样本 | 798 | 98 |
| 类别翻转 | 12 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1055 → 1208 | 145 → 158 |
| 概率变化样本 | 1258 | 161 |
| 最大概率差的均值 | 0.022701 | 0.022238 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.20% | 59.84% |
| 全量 Macro-F1 | 70.00% | 71.32% |

验证集：修复 56 · 退化 15 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_verdict_phrase | 704 | 79 |
| lf_neg_mild_failure_gap | 1609 | 221 |
| lf_neg_confusion_incoherence | 395 | 53 |
| lf_pos_mild_caveat_praise | 992 | 122 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2c2d2ef4d362e2a5e32c4e640a86b3d3386446522dd408d45808a20f4261e6c2 | 37a3b07b302873e34ad325bab9490ca44881fc5ee72c09478862d45143d84c77 |
| results/lf_votes.csv | ea6634a3efb536893ee7b6cb2aa3d16075e85fed28a4aea209c70bf0e282877d | ae33549344edd3409770591a628703c410ff074164e58497acf36d3c53acef48 |
| simple_vote/weak_labels.csv | f337a24cf46ef22a0c6a24d976ea8989bc88786a6d40cfa662c6a823403bcd4a | 55ce0ac8379c2ea47503b4a4239246251d4fd3b10b00dbb4b27f5c028253e0a4 |

</details>
