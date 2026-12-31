# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1741 | 246 |
| LF 覆盖 | 10886 → 11083 | 1586 → 1621 |
| LF 新增 / 丢失覆盖 | 227 / 30 | 38 / 3 |
| 聚合输出 | 10621 → 10689 | 1536 → 1568 |
| 新增 / 丢失输出 | 303 / 235 | 54 / 22 |
| 预测变化样本 | 572 | 78 |
| 类别翻转 | 34 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 620 → 856 | 95 → 130 |
| 概率变化样本 | 764 | 113 |
| 最大概率差的均值 | 0.023648 | 0.023342 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.49% | 82.02% |
| 全量 Macro-F1 | 75.69% | 80.89% |

验证集：修复 45 · 退化 17 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 621 | 85 |
| lf_neg_lex_contrast_net | 599 | 90 |
| lf_neg_service_attitude_pattern | 549 | 68 |
| lf_neg_value_disappoint_lex | 294 | 50 |
| lf_neg_hygiene_wear_lex | 294 | 38 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 7bd5a45382a043f43b8b86e34b9f6859a168aa8365a3b2a56588bc42793029b6 | 393ce78a8d4780dc71ba6adf87f1ab59b6699fd391fba9c770bc9e81affc1dc3 |
| results/lf_votes.csv | 34c14995751a37a275d1bfdb1dc329e356229143667c8eacab1db00921226bb6 | 675472fa90ae0858e1bcce301c873d20fb99ed40429af12e674066c002100582 |
| simple_vote/weak_labels.csv | a1e470a2c88f05eaf80895677b76005505ea21037b11c31a7a3f746e76392d8b | b284c2e190db47f2c514aeb095ba9e169c63f273e3576bdc451108074a817fe7 |

</details>
