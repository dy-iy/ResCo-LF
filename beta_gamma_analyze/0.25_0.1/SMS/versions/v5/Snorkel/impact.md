# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1926 | 205 |
| LF 覆盖 | 3008 → 3516 | 354 → 407 |
| LF 新增 / 丢失覆盖 | 508 / 0 | 53 / 0 |
| 聚合输出 | 3008 → 3516 | 354 → 407 |
| 新增 / 丢失输出 | 508 / 0 | 53 / 0 |
| 预测变化样本 | 515 | 53 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 20 → 25 | 1 → 1 |
| 概率变化样本 | 2627 | 311 |
| 最大概率差的均值 | 0.041787 | 0.049693 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.80% | 80.20% |
| 全量 Macro-F1 | 87.32% | 91.28% |

验证集：修复 52 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_discourse_lexicon_balance | 1376 | 154 |
| lf_ham_informal_style_no_promo | 767 | 84 |
| lf_ham_personal_pronoun_update | 908 | 89 |
| lf_ham_informal_neg_question | 399 | 33 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 328856f38fa57700c60c8091f34fdac4f30e0a88f76f31817caf0e24c399211a | 0b125c10b87032599c35f3969605b9989a27221ce54938ef69ea9241ef7facec |
| results/lf_votes.csv | caf139f732a606a5a9f0df4758cf2f6dd34a2cd53213a8b2fcae0e9c3e83953b | 7f235004177e784bdecb221416d2a08a8630029b65664a34e06dcf0f46eaa625 |
| Snorkel/weak_labels.csv | 44ec657ea3c7103c49f5116d114c0795c09e77d5d1d54a65b2af7fc185e0d39e | f968eb099276e61cd06a79b0c6c06df9302163e2210a54fef47edbd9be4f0cb8 |

</details>
