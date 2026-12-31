# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 33 | 16 |
| LF 覆盖 | 560 → 568 | 77 → 89 |
| LF 新增 / 丢失覆盖 | 16 / 8 | 13 / 1 |
| 聚合输出 | 549 → 559 | 76 → 89 |
| 新增 / 丢失输出 | 18 / 8 | 14 / 1 |
| 预测变化样本 | 26 | 15 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 11 | 1 → 0 |
| 概率变化样本 | 27 | 15 |
| 最大概率差的均值 | 0.007314 | 0.028846 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.15% | 31.54% |
| 全量 Macro-F1 | 40.05% | 46.82% |

验证集：修复 14 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 0900d8bca64afc9079900ab55ea04f3e1695ed4a01b48322b39cfeeec661fb7d | eb7f7afc03ca4c447bdc16dcd793277887c2f32c9c4a79dd044b27b7e8888232 |
| results/lf_votes.csv | bddca47595eb2acbea171450d3e10da72326fead7f014a8b46aae0936f088398 | 8443fb8be8ba5cc4460f9a50d9a49810029cd272b5b9429b9f882170a48dcaa8 |
| simple_vote/weak_labels.csv | 2a1f86e0b4da3e5d44ca1fdb55ed0d45d1b52d0dba4edcccc9addca1f181546e | 7f25c2b01eb532686656012377d058f0684c438655cfff48dcfdde2109375c06 |

</details>
