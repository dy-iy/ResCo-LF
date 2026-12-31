# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 3264 | 422 |
| LF 覆盖 | 13385 → 13706 | 1693 → 1733 |
| LF 新增 / 丢失覆盖 | 404 / 83 | 49 / 9 |
| 聚合输出 | 13385 → 13706 | 1693 → 1733 |
| 新增 / 丢失输出 | 404 / 83 | 49 / 9 |
| 预测变化样本 | 579 | 68 |
| 类别翻转 | 92 | 10 |
| 投票未变但聚合预测变化 | 35 | 4 |
| LF 冲突 | 1055 → 1208 | 145 → 158 |
| 概率变化样本 | 9894 | 1228 |
| 最大概率差的均值 | 0.020274 | 0.019857 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.36% | 60.88% |
| 全量 Macro-F1 | 70.53% | 71.75% |

验证集：修复 44 · 退化 6 · 新增误标 15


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
| Snorkel/metrics.json | 661fbb0f752a038220cb6fa8c23f9263d9ef0fb9ec8733ddc56d88522365aa7d | 464b83d4b8ef1b7e43ecf4dce70deabcecef7ae3d4768e8908675f0730a8825f |
| results/lf_votes.csv | ea6634a3efb536893ee7b6cb2aa3d16075e85fed28a4aea209c70bf0e282877d | ae33549344edd3409770591a628703c410ff074164e58497acf36d3c53acef48 |
| Snorkel/weak_labels.csv | 0f2f2747209b48fa2ef42c40cda9909c768f73195898808d9fc9beb48e90c602 | 3375bb2fab36e3333e0b56ae1ebbd61de24b4b9cb7cdacf6960108970e54dad9 |

</details>
