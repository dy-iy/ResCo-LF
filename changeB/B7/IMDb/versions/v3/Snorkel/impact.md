# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7990 | 974 |
| LF 覆盖 | 10345 → 12444 | 1293 → 1540 |
| LF 新增 / 丢失覆盖 | 2149 / 50 | 250 / 3 |
| 聚合输出 | 10345 → 12444 | 1293 → 1540 |
| 新增 / 丢失输出 | 2149 / 50 | 250 / 3 |
| 预测变化样本 | 2439 | 282 |
| 类别翻转 | 240 | 29 |
| 投票未变但聚合预测变化 | 2 | 1 |
| LF 冲突 | 487 → 711 | 72 → 99 |
| 概率变化样本 | 11192 | 1373 |
| 最大概率差的均值 | 0.086641 | 0.081027 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.72% | 53.68% |
| 全量 Macro-F1 | 58.52% | 66.41% |

验证集：修复 235 · 退化 11 · 新增误标 44


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 730 | 83 |
| lf_pos_verdict_phrase | 250 | 27 |
| lf_neg_quality_lex_tail | 4101 | 516 |
| lf_pos_craft_praise_lex | 2589 | 296 |
| lf_neg_expectation_gap | 704 | 99 |
| lf_pos_underdog_rebuttal | 620 | 82 |
| lf_neg_firstperson_dislike | 86 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0fe487b1b43053eac961c450ec0b693ddd3440ab8fe3535061178174dfd7932e | 0c13673c381662b64efb8018fc22ec42a204dca446bfe5900806756ce262a5eb |
| results/lf_votes.csv | 77dd58559ac88c0f9dc7cc6e56c6dd7118ee01d0e815944a8e54abc94f333f82 | 76c232f6de7d3286dc699d872388b0a0d9e58f5e2afaa956e70ebdf0386c142a |
| Snorkel/weak_labels.csv | ae5b121bee7a11a0a194c761f3a9fd36b249d574102ec65b09db4c353e50436a | 8e395f764f99169d0e850de16702a44289e0391ea77161e102798f5e467a155b |

</details>
