# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 121 | 16 |
| LF 覆盖 | 862 → 868 | 115 → 117 |
| LF 新增 / 丢失覆盖 | 51 / 45 | 8 / 6 |
| 聚合输出 | 862 → 868 | 115 → 117 |
| 新增 / 丢失输出 | 51 / 45 | 8 / 6 |
| 预测变化样本 | 402 | 52 |
| 类别翻转 | 306 | 38 |
| 投票未变但聚合预测变化 | 302 | 37 |
| LF 冲突 | 14 → 11 | 0 → 0 |
| 概率变化样本 | 887 | 120 |
| 最大概率差的均值 | 0.071594 | 0.066254 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.38% | 28.46% |
| 全量 Macro-F1 | 53.45% | 39.53% |

验证集：修复 7 · 退化 38 · 新增误标 39


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_no_gender_terms | 56 | 7 |
| lf_new_nonsexist_idiom_simile | 53 | 5 |
| lf_new_nonsexist_condemn_sexism | 3 | 2 |
| lf_new_sexist_profession_dismissal | 4 | 1 |
| lf_new_sexist_gender_preference_claim | 5 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a521c6f33f5a059552b54da5b01fb6f454d9e1a98305642c9e011c581a110f99 | b52132d7f27edc58283a3978a1caf8934ff1e0f13f13264936fe21a8a516e081 |
| results/lf_votes.csv | 259e823e94722d6a58790c598f0b8a02bc49d681373fac75ca48697ea7d46884 | c84dbb13697467421a6335ac0d20bd177e5e75c7e6ed9b16a8b849a82cff0fef |
| Snorkel/weak_labels.csv | 79ef6d4db9e651c9275c274ef37886d2aa3b8b4e7fcac2ae0905f2dc617e606a | aab832d9e8b8be7830b0deb7895b4b43e3ae83b6f8e0ed6d456f37f4df5071e5 |

</details>
