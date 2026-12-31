# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1843 | 289 |
| LF 覆盖 | 11388 → 11428 | 1656 → 1659 |
| LF 新增 / 丢失覆盖 | 90 / 50 | 13 / 10 |
| 聚合输出 | 11388 → 11428 | 1656 → 1659 |
| 新增 / 丢失输出 | 90 / 50 | 13 / 10 |
| 预测变化样本 | 362 | 56 |
| 类别翻转 | 222 | 33 |
| 投票未变但聚合预测变化 | 39 | 8 |
| LF 冲突 | 1115 → 1341 | 163 → 199 |
| 概率变化样本 | 9370 | 1370 |
| 最大概率差的均值 | 0.024587 | 0.026285 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 84.15% | 83.33% |
| 全量 Macro-F1 | 82.68% | 82.09% |

验证集：修复 16 · 退化 31 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 149 | 23 |
| lf_neg_value_standard_complaint | 141 | 24 |
| lf_neg_negated_praise_context | 1266 | 197 |
| lf_neg_reservation_mismatch | 110 | 20 |
| lf_neg_lexicon_balance_v2 | 381 | 65 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5fce95c6c0446cf6b452688a92e55477e94d765431ed4b3a00bf549c2102ed95 | 0648998059b4a83de3ca318a3f74adf4452a52918eb6569f3535d676d35936aa |
| results/lf_votes.csv | d96e1898bac4b65c7b03fc6e99ca314a14761a6c4ecd885f265a36c437d275fc | feb26a2ac5fdbcfa2d010676df83e78032526ede013b7a816ec13779d837d156 |
| Snorkel/weak_labels.csv | fa72c9ff5505f3008590cd991db46d599c47473257734c7f34e51a937743d29a | 37a000f49bb968685ab52ee18a28842a817405f9b64cb956a89444bf82f2dfe9 |

</details>
