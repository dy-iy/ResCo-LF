# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 97 | 18 |
| LF 覆盖 | 606 → 654 | 77 → 85 |
| LF 新增 / 丢失覆盖 | 61 / 13 | 13 / 5 |
| 聚合输出 | 600 → 649 | 77 → 85 |
| 新增 / 丢失输出 | 64 / 15 | 13 / 5 |
| 预测变化样本 | 80 | 18 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 6 | 0 → 0 |
| 概率变化样本 | 80 | 18 |
| 最大概率差的均值 | 0.022216 | 0.034615 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.92% | 30.38% |
| 全量 Macro-F1 | 39.58% | 44.71% |

验证集：修复 11 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_add_nonsexist_mkr_tv_context | 17 | 5 |
| lf_add_sexist_gender_prohibition | 44 | 7 |
| lf_add_sexist_stereotype_adjectives | 11 | 2 |
| lf_add_nonsexist_like_a_man | 26 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4ddb35eaefea4e91476c7b33799125e85833a349eb16491284edaac00173fb91 | 0d779b3fc269f2208adc7d2fe312429de26bc0bc9800c206f602c285704347e2 |
| results/lf_votes.csv | 512003424fc123b3fe092032fbca57cca7e19c02dcc60a9b78d2829a96e282d0 | 23e289c48fe68ab497f62c4930d0bf0858b165abe16ebd8f608dc66a3f15ed24 |
| simple_vote/weak_labels.csv | c13c08a4279ef337a79dbed32a701b84c43469e71978773b66a1a477cdd0fd3d | 0860b20ee21ff6c32c1e6d60130ed0fcd9468402434f7ed6981e07fccd518ff2 |

</details>
