# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 97 | 18 |
| LF 覆盖 | 606 → 654 | 77 → 85 |
| LF 新增 / 丢失覆盖 | 61 / 13 | 13 / 5 |
| 聚合输出 | 606 → 654 | 77 → 85 |
| 新增 / 丢失输出 | 61 / 13 | 13 / 5 |
| 预测变化样本 | 75 | 18 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 7 → 6 | 0 → 0 |
| 概率变化样本 | 595 | 81 |
| 最大概率差的均值 | 0.014965 | 0.021655 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 23.08% | 26.15% |
| 全量 Macro-F1 | 35.31% | 39.19% |

验证集：修复 11 · 退化 3 · 新增误标 2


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
| Snorkel/metrics.json | 9c00d72afbe98e98041a3fe6a3e36cb84bf3052d08887d609ae012f6f15e1fdd | 3f56ebe02c4c33e2f00067a778af3050e714ba2acd43129bcfd0d1038d793c16 |
| results/lf_votes.csv | 512003424fc123b3fe092032fbca57cca7e19c02dcc60a9b78d2829a96e282d0 | 23e289c48fe68ab497f62c4930d0bf0858b165abe16ebd8f608dc66a3f15ed24 |
| Snorkel/weak_labels.csv | 542e5dbd42889d865ce3c29fbda1e5b67b288abc98f96b728512ed4137efd015 | 422df56ea895de876284525c59cc5383432e257aa43de9491b5b2331d3b44ea9 |

</details>
