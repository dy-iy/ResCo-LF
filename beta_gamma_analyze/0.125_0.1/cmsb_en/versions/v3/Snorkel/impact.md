# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 173 | 28 |
| LF 覆盖 | 466 → 606 | 57 → 77 |
| LF 新增 / 丢失覆盖 | 144 / 4 | 23 / 3 |
| 聚合输出 | 466 → 606 | 57 → 77 |
| 新增 / 丢失输出 | 144 / 4 | 23 / 3 |
| 预测变化样本 | 154 | 26 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 5 → 7 | 0 → 0 |
| 概率变化样本 | 541 | 74 |
| 最大概率差的均值 | 0.031299 | 0.037031 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 23.08% |
| 全量 Macro-F1 | 30.09% | 35.31% |

验证集：修复 10 · 退化 0 · 新增误标 13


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
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | 9c00d72afbe98e98041a3fe6a3e36cb84bf3052d08887d609ae012f6f15e1fdd |
| results/lf_votes.csv | 83dab8f3a48ec643e85d8ca91e5a9c8de83f49e124d94895cb9a82abb0d7d52f | 512003424fc123b3fe092032fbca57cca7e19c02dcc60a9b78d2829a96e282d0 |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | 542e5dbd42889d865ce3c29fbda1e5b67b288abc98f96b728512ed4137efd015 |

</details>
