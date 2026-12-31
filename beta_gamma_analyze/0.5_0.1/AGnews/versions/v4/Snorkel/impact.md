# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14910 | 1528 |
| LF 覆盖 | 44345 → 49382 | 5489 → 5978 |
| LF 新增 / 丢失覆盖 | 5696 / 659 | 591 / 102 |
| 聚合输出 | 44345 → 49382 | 5489 → 5978 |
| 新增 / 丢失输出 | 5696 / 659 | 591 / 102 |
| 预测变化样本 | 7249 | 776 |
| 类别翻转 | 894 | 83 |
| 投票未变但聚合预测变化 | 52 | 2 |
| LF 冲突 | 2282 → 2804 | 240 → 295 |
| 概率变化样本 | 49526 | 6020 |
| 最大概率差的均值 | 0.091278 | 0.081724 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.57% | 44.88% |
| 全量 Macro-F1 | 55.33% | 59.82% |

验证集：修复 588 · 退化 70 · 新增误标 85


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 980 | 94 |
| lf_biz_bankruptcy_distress | 549 | 91 |
| lf_biz_company_deal_lexicon | 6294 | 598 |
| lf_tech_web_services | 5038 | 524 |
| lf_world_casualty_official | 2423 | 251 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b9ed5ee028868a794823e3641597e70cc899afed193b31731610d12ba3773aac | b799aeca764695c4dcc0411216aaad8bd4671f072cb4daa327a30539fcbe05d6 |
| results/lf_votes.csv | 8cdb409edc4d747909f17618c4516e382461254539c9f2863e9356f2428037d1 | 8e246a95053288dc9453734c664edca93d5addf92bbdff38767370bbf7e12530 |
| Snorkel/weak_labels.csv | 82bb27bd91796daf1e36fdf67c0ed4916c435d5f1a5a61ec588e499db9fe5b26 | 2153aba89c8bce919e30da47db2cb35cecbeb77ff8bf82605bca5458bbf3d29d |

</details>
