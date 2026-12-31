# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1577 | 185 |
| LF 覆盖 | 2710 → 3131 | 347 → 399 |
| LF 新增 / 丢失覆盖 | 427 / 6 | 52 / 0 |
| 聚合输出 | 2710 → 3131 | 347 → 399 |
| 新增 / 丢失输出 | 427 / 6 | 52 / 0 |
| 预测变化样本 | 501 | 61 |
| 类别翻转 | 68 | 9 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 35 → 91 | 4 → 12 |
| 概率变化样本 | 2893 | 367 |
| 最大概率差的均值 | 0.064960 | 0.065098 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.73% | 30.42% |
| 全量 Macro-F1 | 37.82% | 43.74% |

验证集：修复 50 · 退化 0 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 247 | 22 |
| lf_negative_craft_flaws | 224 | 34 |
| lf_negative_concessive_verdict | 923 | 103 |
| lf_positive_emotional_resonance | 196 | 20 |
| lf_positive_endorsement_phrases | 199 | 33 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 71022a98654518eae4a8d6d7a047f5d39d3d35f216d684ec104e4f6955e88167 | 5f524fdb5b4af461258d87b5a1c8714b99ea12f340ca860d01d5dd5992d13921 |
| results/lf_votes.csv | a7a0df3c4571345b11db5b68823ba42987f38172e715ca64464b62c67319a2aa | 5f731b9b5a5d5f0b063635e18b08441f99a542603768676a6f96d897b1355a17 |
| Snorkel/weak_labels.csv | ec540bca83106f9aeea269066cb3bdfbcdda735d523656ff8bec8fc4e4d8f88f | d3f96035b8f6a3f239d08aa5d27e7577884ebe215d838935d10644703f6c34e1 |

</details>
