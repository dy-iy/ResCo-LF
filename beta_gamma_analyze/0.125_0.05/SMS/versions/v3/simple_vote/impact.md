# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 903 | 110 |
| LF 覆盖 | 1609 → 2061 | 193 → 249 |
| LF 新增 / 丢失覆盖 | 452 / 0 | 56 / 0 |
| 聚合输出 | 1603 → 2055 | 192 → 248 |
| 新增 / 丢失输出 | 452 / 0 | 56 / 0 |
| 预测变化样本 | 452 | 56 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 15 | 1 → 1 |
| 概率变化样本 | 452 | 56 |
| 最大概率差的均值 | 0.049442 | 0.056000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 49.40% |
| 全量 Macro-F1 | 69.29% | 76.06% |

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
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | c71f5c319bec3b95ddd66982f5dd88860440c20fd19f36ce76b7c94ec077adeb |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | 001fbbb14e8b2b703eddda8f08d5f0d904d9e4b5d71403b50fbc9ab7993331bb |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | b64e6bc034ad498b2ac107206e5f67aeb06812372af715cccf478e8f07350fa8 |

</details>
