# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 33 | 16 |
| LF 覆盖 | 560 → 568 | 77 → 89 |
| LF 新增 / 丢失覆盖 | 16 / 8 | 13 / 1 |
| 聚合输出 | 560 → 568 | 77 → 89 |
| 新增 / 丢失输出 | 16 / 8 | 13 / 1 |
| 预测变化样本 | 26 | 14 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 11 | 1 → 0 |
| 概率变化样本 | 295 | 52 |
| 最大概率差的均值 | 0.003492 | 0.012340 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.77% | 26.92% |
| 全量 Macro-F1 | 39.65% | 40.08% |

验证集：修复 4 · 退化 1 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_individual_insult | 13 | 2 |
| lf_sexist_gender_trait_claim | 6 | 4 |
| lf_nonsexist_height_gender_selfdesc | 12 | 5 |
| lf_nonsexist_sexism_critique | 2 | 1 |
| lf_sexist_preference_aversion | 0 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 702d6d83172dc8f00b3e6e238ae1f0aa48f79647d775e8ec402d29d3f8bc77c6 | 7f0a011f9534cd12a5ad797c92d2360159c50006f73a0126e3ad79692eb9ff7b |
| results/lf_votes.csv | bddca47595eb2acbea171450d3e10da72326fead7f014a8b46aae0936f088398 | 8443fb8be8ba5cc4460f9a50d9a49810029cd272b5b9429b9f882170a48dcaa8 |
| Snorkel/weak_labels.csv | baa3c650ed80f6ba88b25e13d14586d9253315c09116d310878208151339e538 | 5424a5f9f020bd3f48a84b1023665e9c21d94fcb65a790fc5300bb5ced5229c8 |

</details>
