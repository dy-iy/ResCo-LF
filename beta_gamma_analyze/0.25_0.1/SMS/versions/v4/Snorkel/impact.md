# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1139 | 134 |
| LF 覆盖 | 2531 → 3008 | 299 → 354 |
| LF 新增 / 丢失覆盖 | 477 / 0 | 55 / 0 |
| 聚合输出 | 2531 → 3008 | 299 → 354 |
| 新增 / 丢失输出 | 477 / 0 | 55 / 0 |
| 预测变化样本 | 477 | 55 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 20 | 1 → 1 |
| 概率变化样本 | 2522 | 304 |
| 最大概率差的均值 | 0.017542 | 0.019119 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.20% | 69.80% |
| 全量 Macro-F1 | 82.69% | 87.32% |

验证集：修复 53 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_short_casual_no_promo | 855 | 97 |
| lf_spam_adult_promo | 18 | 3 |
| lf_ham_personal_emotion_narrative | 192 | 25 |
| lf_ham_gud_care_culture | 152 | 19 |
| lf_ham_affection_wellwish | 131 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f7d7041076e2f419cd99d21fb78261248b12dddf605685b417412e9314564844 | 328856f38fa57700c60c8091f34fdac4f30e0a88f76f31817caf0e24c399211a |
| results/lf_votes.csv | fd4987e54683a42acc990c53e09fff59f0230e491f3b9a02d08f5a9cc9e35695 | caf139f732a606a5a9f0df4758cf2f6dd34a2cd53213a8b2fcae0e9c3e83953b |
| Snorkel/weak_labels.csv | 429b97131288172fac805c716907eab3645c15d96e632a2f94a9cefdbf1977ec | 44ec657ea3c7103c49f5116d114c0795c09e77d5d1d54a65b2af7fc185e0d39e |

</details>
