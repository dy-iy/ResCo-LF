# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 81 | 14 |
| LF 覆盖 | 637 → 677 | 89 → 101 |
| LF 新增 / 丢失覆盖 | 40 / 0 | 12 / 0 |
| 聚合输出 | 637 → 677 | 89 → 101 |
| 新增 / 丢失输出 | 40 / 0 | 12 / 0 |
| 预测变化样本 | 40 | 12 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 0 → 0 |
| 概率变化样本 | 630 | 97 |
| 最大概率差的均值 | 0.011919 | 0.020105 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.46% | 32.31% |
| 全量 Macro-F1 | 42.34% | 46.54% |

验证集：修复 10 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_female_ability_dismissal | 39 | 4 |
| lf_new_sexist_role_dna_phrase | 4 | 3 |
| lf_new_nonsexist_women_life_positive | 26 | 4 |
| lf_new_nonsexist_meta_sexism_critique | 4 | 2 |
| lf_new_sexist_gender_joke_format | 8 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b3475c7f6f57b64550da3249bd843c0d1b21469f265bb967d6aae29473ce6152 | c0ce96ee77ec98bcdb373e3ef15d596f40df862aa9bf89f24aa91f050874fdad |
| results/lf_votes.csv | 1821c1c568f413b0539b6cacb318ef1c178e284039c34dea5c9b42ad6f6f0ec5 | 06195b16cec77539f85d208869f6c9347dc82b5b5731cc97adb6f30e9fec665a |
| Snorkel/weak_labels.csv | 67a325a8f881894575f88c4cfb7082323e5e2fa3c62bcf1b8a92a5b0ea013c9a | 34f3fe8b2b66b48866f365e2463294fc7fda39efc9b5d9833cec6600892f3257 |

</details>
