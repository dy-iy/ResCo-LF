# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 929 | 144 |
| LF 覆盖 | 3131 → 3583 | 399 → 469 |
| LF 新增 / 丢失覆盖 | 452 / 0 | 70 / 0 |
| 聚合输出 | 3131 → 3583 | 399 → 469 |
| 新增 / 丢失输出 | 452 / 0 | 70 / 0 |
| 预测变化样本 | 463 | 72 |
| 类别翻转 | 11 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 91 → 135 | 12 → 18 |
| 概率变化样本 | 2649 | 360 |
| 最大概率差的均值 | 0.020425 | 0.027019 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.42% | 35.31% |
| 全量 Macro-F1 | 43.74% | 48.23% |

验证集：修复 53 · 退化 1 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_worth_seeing | 2 | 1 |
| lf_positive_humane_insight | 801 | 125 |
| lf_negative_safe_or_superficial | 66 | 13 |
| lf_negative_episodic_or_unfocused | 58 | 5 |
| lf_negative_lacks_connection | 12 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5f524fdb5b4af461258d87b5a1c8714b99ea12f340ca860d01d5dd5992d13921 | 94dc56e60799358f003ccb0cb01fa57ba340f57d92200e08dc5212b4941e1d69 |
| results/lf_votes.csv | 5f731b9b5a5d5f0b063635e18b08441f99a542603768676a6f96d897b1355a17 | 8334ec4459851f5fdd602ded9c3e772f0211d72a675708661193d34c2603aad5 |
| Snorkel/weak_labels.csv | d3f96035b8f6a3f239d08aa5d27e7577884ebe215d838935d10644703f6c34e1 | 19fe70e24b0026348be026248e0d62f5e89645f7b35f438c4acad05025897175 |

</details>
