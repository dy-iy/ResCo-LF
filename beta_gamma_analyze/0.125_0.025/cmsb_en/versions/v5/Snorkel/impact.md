# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 162 | 24 |
| LF 覆盖 | 661 → 727 | 90 → 103 |
| LF 新增 / 丢失覆盖 | 68 / 2 | 15 / 2 |
| 聚合输出 | 661 → 727 | 90 → 103 |
| 新增 / 丢失输出 | 68 / 2 | 15 / 2 |
| 预测变化样本 | 70 | 17 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 14 | 0 → 1 |
| 概率变化样本 | 668 | 100 |
| 最大概率差的均值 | 0.016682 | 0.030741 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.54% | 31.15% |
| 全量 Macro-F1 | 39.36% | 44.61% |

验证集：修复 14 · 退化 2 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_mkr_context | 3 | 2 |
| lf_sexist_preference_aversion | 44 | 8 |
| lf_nonsexist_quote_gender_respect | 78 | 6 |
| lf_sexist_group_negative_predicate | 26 | 5 |
| lf_sexist_disclaimer_female_variant | 18 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 49b988cb386e1b7ac7002aa5b99729bd7540aa793319430b6b104033e126dce0 | 9aa50337348ac19712ef2024e4254cdaf91c3089fd01a52667db0ac1f3f731ec |
| results/lf_votes.csv | 81dc74895808e190694d11e8dac355c21282e76ee5b75d66fc927bc989c53bbd | 554b4de60448797867b34c5a6b1927212b6d49a12535b0261a302417f6b62fa1 |
| Snorkel/weak_labels.csv | 7508df39c60b18f292dccb6d23c557f074e2fdf883c817488a6cc0cc320f054d | 6bd65d5626345ae0ab2f2aa8af4763be1a6916d396b61d6ecca1422827546fb3 |

</details>
