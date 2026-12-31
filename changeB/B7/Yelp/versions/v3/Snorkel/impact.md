# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 13800 | 1900 |
| LF 覆盖 | 13718 → 18868 | 1761 → 2488 |
| LF 新增 / 丢失覆盖 | 5983 / 833 | 813 / 86 |
| 聚合输出 | 13718 → 18868 | 1761 → 2488 |
| 新增 / 丢失输出 | 5983 / 833 | 813 / 86 |
| 预测变化样本 | 7150 | 959 |
| 类别翻转 | 334 | 60 |
| 投票未变但聚合预测变化 | 12 | 0 |
| LF 冲突 | 464 → 1038 | 60 → 132 |
| 概率变化样本 | 17745 | 2242 |
| 最大概率差的均值 | 0.102004 | 0.108976 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.29% | 58.61% |
| 全量 Macro-F1 | 55.38% | 70.52% |

验证集：修复 722 · 退化 64 · 新增误标 151


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_return | 67 | 11 |
| lf_pos_lexicon_weighted | 1735 | 220 |
| lf_neg_service_wait_lex | 4990 | 648 |
| lf_pos_short_strong_lex | 3134 | 443 |
| lf_neg_hype_value_pattern | 2269 | 264 |
| lf_neg_letdown_tail_lex | 1429 | 184 |
| lf_pos_exceed_expectation_pattern | 2851 | 494 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 309dd4277ea7eecab5eff577bd39839bf3b53c78ce2a79dab209307d8e541ef7 | b15d8b604a5b2ed577ff1ba55b959aa2af61a3bd1deefa75d01e2b608ce17ac1 |
| results/lf_votes.csv | 7ca3365fa8e3e5b8ee2af04ed3deb09aaab9983370503e5516510b2cc9108b7f | bd051c8f44af3b9699e5fd206a056b42a0636e7378c0ba30d283412febc17def |
| Snorkel/weak_labels.csv | b1d5a15da87236d2e3104e8c77e12aec2739daff40c69d9ca172a980e49e153e | 9f7088030696e9b3d44e2cf206b7d8510ed99b88763407a142db64dbeafcfec7 |

</details>
