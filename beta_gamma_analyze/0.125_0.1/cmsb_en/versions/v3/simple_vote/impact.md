# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 173 | 28 |
| LF 覆盖 | 466 → 606 | 57 → 77 |
| LF 新增 / 丢失覆盖 | 144 / 4 | 23 / 3 |
| 聚合输出 | 461 → 600 | 57 → 77 |
| 新增 / 丢失输出 | 147 / 8 | 23 / 3 |
| 预测变化样本 | 155 | 26 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 7 | 0 → 0 |
| 概率变化样本 | 155 | 26 |
| 最大概率差的均值 | 0.042329 | 0.050000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 26.92% |
| 全量 Macro-F1 | 29.82% | 39.58% |

验证集：修复 20 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 7 | 3 |
| lf_add_nonsexist_mkr_tv_context | 117 | 16 |
| lf_add_sexist_dismissive_first_person | 40 | 5 |
| lf_add_sexist_traditional_roles | 12 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | 4ddb35eaefea4e91476c7b33799125e85833a349eb16491284edaac00173fb91 |
| results/lf_votes.csv | 83dab8f3a48ec643e85d8ca91e5a9c8de83f49e124d94895cb9a82abb0d7d52f | 512003424fc123b3fe092032fbca57cca7e19c02dcc60a9b78d2829a96e282d0 |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | c13c08a4279ef337a79dbed32a701b84c43469e71978773b66a1a477cdd0fd3d |

</details>
