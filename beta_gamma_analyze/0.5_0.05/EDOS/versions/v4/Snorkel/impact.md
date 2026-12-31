# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3259 | 494 |
| LF 覆盖 | 2254 → 4503 | 343 → 678 |
| LF 新增 / 丢失覆盖 | 2521 / 272 | 378 / 43 |
| 聚合输出 | 2254 → 4503 | 343 → 678 |
| 新增 / 丢失输出 | 2521 / 272 | 378 / 43 |
| 预测变化样本 | 2954 | 451 |
| 类别翻转 | 161 | 30 |
| 投票未变但聚合预测变化 | 96 | 20 |
| LF 冲突 | 115 → 92 | 16 → 22 |
| 概率变化样本 | 4775 | 721 |
| 最大概率差的均值 | 0.044060 | 0.046712 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.00% | 28.40% |
| 全量 Macro-F1 | 15.70% | 31.99% |

验证集：修复 341 · 退化 33 · 新增误标 67


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_violent_threat_female | 415 | 62 |
| lf_new_class0_generic_profanity | 1976 | 300 |
| lf_new_class1_stereotype_generalization | 240 | 41 |
| lf_new_class1_gendered_mockery_roles | 38 | 4 |
| lf_new_class0_positive_women_lexicon | 754 | 117 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 01a053dfe4c04d69aadabef5d186060becfbeebec0d90e6d4dd40b90d82adac6 | 1451bb9a963f44a48886b4685b0d02c34bbb1e3bbdb956a070f28e9a4a1f2f97 |
| results/lf_votes.csv | 107395b4c025461273d289213b2727bf904c3e80343046dd0ae39e861e0a2e26 | 9b9a2de7cb0ab9d6ed21a66e4c3a1cee6aabd1e5d146779814e83f5f585411d8 |
| Snorkel/weak_labels.csv | 2380b3cbf8395c39496e0d4b1dfa853ea1153757376e899dea65cf5da3da220c | c413f80221642b13e0261cdfc54deb85cb90e24ac38cf72d2e5066328154b430 |

</details>
