# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2572 | 366 |
| LF 覆盖 | 11550 → 11571 | 1690 → 1690 |
| LF 新增 / 丢失覆盖 | 43 / 22 | 2 / 2 |
| 聚合输出 | 11082 → 11159 | 1615 → 1635 |
| 新增 / 丢失输出 | 176 / 99 | 30 / 10 |
| 预测变化样本 | 285 | 42 |
| 类别翻转 | 10 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1631 → 1603 | 234 → 228 |
| 概率变化样本 | 666 | 100 |
| 最大概率差的均值 | 0.010685 | 0.009995 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.40% | 83.55% |
| 全量 Macro-F1 | 82.08% | 82.67% |

验证集：修复 23 · 退化 2 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_booking_dispute | 372 | 55 |
| lf_pos_tail_verdict_mixed | 1654 | 227 |
| lf_neg_expectation_gap | 317 | 51 |
| lf_neg_service_food_failure | 480 | 76 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e4793fdff59ae964852977c7062db73fc83241977154d926c9e9664d5d8688bf | 3b33a462574d53956a0b622732dfd97b88cc479793d6ab58a211d6733ee944b4 |
| results/lf_votes.csv | f1efb739bc0e8262b38ca4d3e5d323e0cf9d9b87d486f28b228d715c9b4ca64d | 4526b81242a7183c04e0792df94bf72e9ec835c9fcf571a568a3c85c26ed01fe |
| simple_vote/weak_labels.csv | 1a00d29133592acaa1d74ce02be5682ee1fc91077c1bbda03927574589fc4205 | 574490e048e2498119c8dad7aba1966d927dc0a71ea3e3b5dc823a2d9a3e7352 |

</details>
