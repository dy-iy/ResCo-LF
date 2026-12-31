# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 903 | 110 |
| LF 覆盖 | 1609 → 2061 | 193 → 249 |
| LF 新增 / 丢失覆盖 | 452 / 0 | 56 / 0 |
| 聚合输出 | 1609 → 2061 | 193 → 249 |
| 新增 / 丢失输出 | 452 / 0 | 56 / 0 |
| 预测变化样本 | 456 | 56 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 15 → 15 | 1 → 1 |
| 概率变化样本 | 1563 | 181 |
| 最大概率差的均值 | 0.014589 | 0.016885 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 43.20% |
| 全量 Macro-F1 | 48.78% | 55.33% |

验证集：修复 56 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_casual_lex_ham | 546 | 73 |
| lf_ph_placeholder_ham | 161 | 18 |
| lf_warm_greeting_ham | 199 | 21 |
| lf_first_person_no_promo_ham | 235 | 29 |
| lf_know_particle_ham | 45 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | 32050cfa0fc31a08dab3e845500b6b10573433cf0b841168243e3b70840f21ea |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | 001fbbb14e8b2b703eddda8f08d5f0d904d9e4b5d71403b50fbc9ab7993331bb |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | 9095683a538b5012a2f817719cf8ad521ff72a6a272402c1ef9a42dfed1548e9 |

</details>
