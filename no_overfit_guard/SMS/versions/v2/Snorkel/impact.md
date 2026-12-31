# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2252 | 245 |
| LF 覆盖 | 266 → 2348 | 30 → 255 |
| LF 新增 / 丢失覆盖 | 2082 / 0 | 225 / 0 |
| 聚合输出 | 266 → 2348 | 30 → 255 |
| 新增 / 丢失输出 | 2082 / 0 | 225 / 0 |
| 预测变化样本 | 2259 | 244 |
| 类别翻转 | 177 | 19 |
| 投票未变但聚合预测变化 | 73 | 8 |
| LF 冲突 | 0 → 14 | 0 → 3 |
| 概率变化样本 | 2348 | 255 |
| 最大概率差的均值 | 0.111678 | 0.109026 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.40% | 50.20% |
| 全量 Macro-F1 | 2.58% | 71.04% |

验证集：修复 240 · 退化 1 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_personal_convo | 1759 | 187 |
| lf_spam_premium_shortcode | 301 | 31 |
| lf_spam_link_promo | 149 | 19 |
| lf_ham_placeholder | 187 | 18 |
| lf_ok_ack | 20 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d43943492cd0a62aabf25388e485fc229b3e4a3c96e84f3c3d35cd7dfe3fceab | 6751b0c8f904994368504d02fc8d6be0d621d822694ce69d862db2053f1efc62 |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 602cb6e143e03255aa3f9cb5dd47df00cc379c81329e014c6eb08736c6241afa |
| Snorkel/weak_labels.csv | b20323553287591a5f20eb6a671d224da4ff0fa8847cad5c404f94caa3d22880 | efbb9012d2efd98be060bf5abdd8568e94f9b796058bf69f4bd927a1e4698f77 |

</details>
