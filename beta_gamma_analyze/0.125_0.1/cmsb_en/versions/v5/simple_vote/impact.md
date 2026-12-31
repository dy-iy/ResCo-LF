# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 17 | 5 |
| LF 覆盖 | 654 → 659 | 85 → 89 |
| LF 新增 / 丢失覆盖 | 5 / 0 | 4 / 0 |
| 聚合输出 | 649 → 654 | 85 → 89 |
| 新增 / 丢失输出 | 5 / 0 | 4 / 0 |
| 预测变化样本 | 5 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 6 | 0 → 0 |
| 概率变化样本 | 5 | 4 |
| 最大概率差的均值 | 0.001371 | 0.007692 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.38% | 31.54% |
| 全量 Macro-F1 | 44.71% | 45.85% |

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
| simple_vote/metrics.json | 0d779b3fc269f2208adc7d2fe312429de26bc0bc9800c206f602c285704347e2 | ea786856a4e2fbc9df85225fa8c916c148e9dae73c7a2d102de0ba4a3fc6e19a |
| results/lf_votes.csv | 23e289c48fe68ab497f62c4930d0bf0858b165abe16ebd8f608dc66a3f15ed24 | ee0089f162e51c27cfb5cff6e6d91e9e2823b615687d735ff35b759b96c55b30 |
| simple_vote/weak_labels.csv | 0860b20ee21ff6c32c1e6d60130ed0fcd9468402434f7ed6981e07fccd518ff2 | d612e6e76c9792b2250080f0dc7647b638efdfa5f2028790e3d0c5a6eefcd868 |

</details>
