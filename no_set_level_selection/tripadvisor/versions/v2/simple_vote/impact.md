# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 10458 | 1521 |
| LF 覆盖 | 5290 → 10886 | 753 → 1586 |
| LF 新增 / 丢失覆盖 | 5596 / 0 | 833 / 0 |
| 聚合输出 | 5176 → 10621 | 742 → 1536 |
| 新增 / 丢失输出 | 5558 / 113 | 819 / 25 |
| 预测变化样本 | 5731 | 850 |
| 类别翻转 | 60 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 134 → 620 | 13 → 95 |
| 概率变化样本 | 5891 | 874 |
| 最大概率差的均值 | 0.224678 | 0.233716 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.47% | 80.49% |
| 全量 Macro-F1 | 50.67% | 75.69% |

验证集：修复 782 · 退化 13 · 新增误标 43


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance_net | 9051 | 1345 |
| lf_pos_aspect_praise | 6140 | 903 |
| lf_neg_lexicon_balance_net | 502 | 73 |
| lf_neg_facility_failure_pattern | 678 | 95 |
| lf_neg_verdict_severe | 342 | 49 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 73c696266386d4129dbbd66dcdcbd50bd626f3f3deb2bdb8cb3f44b4fb9b4e75 | 7bd5a45382a043f43b8b86e34b9f6859a168aa8365a3b2a56588bc42793029b6 |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | 34c14995751a37a275d1bfdb1dc329e356229143667c8eacab1db00921226bb6 |
| simple_vote/weak_labels.csv | 79da520d3400dffdf337abc79d5f9275f24b2815521116bbfbcad8900ed8d306 | a1e470a2c88f05eaf80895677b76005505ea21037b11c31a7a3f746e76392d8b |

</details>
