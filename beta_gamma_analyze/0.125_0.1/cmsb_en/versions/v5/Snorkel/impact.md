# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 17 | 5 |
| LF 覆盖 | 654 → 659 | 85 → 89 |
| LF 新增 / 丢失覆盖 | 5 / 0 | 4 / 0 |
| 聚合输出 | 654 → 659 | 85 → 89 |
| 新增 / 丢失输出 | 5 / 0 | 4 / 0 |
| 预测变化样本 | 5 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 6 | 0 → 0 |
| 概率变化样本 | 587 | 81 |
| 最大概率差的均值 | 0.001852 | 0.007845 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.15% | 27.31% |
| 全量 Macro-F1 | 39.19% | 40.42% |

验证集：修复 3 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_add_sexist_ability_denial | 8 | 1 |
| lf_add_nonsexist_attributed_quote | 9 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3f56ebe02c4c33e2f00067a778af3050e714ba2acd43129bcfd0d1038d793c16 | c1743ca559153072537d305c4bf9032baa658993b3ed5f261f75f1abf31d5514 |
| results/lf_votes.csv | 23e289c48fe68ab497f62c4930d0bf0858b165abe16ebd8f608dc66a3f15ed24 | ee0089f162e51c27cfb5cff6e6d91e9e2823b615687d735ff35b759b96c55b30 |
| Snorkel/weak_labels.csv | 422df56ea895de876284525c59cc5383432e257aa43de9491b5b2331d3b44ea9 | af5ac092d15f68bbf19631f5935ff14cb00e2abe70ca55a8b946beb91a8d59d2 |

</details>
