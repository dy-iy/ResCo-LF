# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 383 | 46 |
| LF 覆盖 | 127 → 466 | 14 → 57 |
| LF 新增 / 丢失覆盖 | 339 / 0 | 43 / 0 |
| 聚合输出 | 127 → 466 | 14 → 57 |
| 新增 / 丢失输出 | 339 / 0 | 43 / 0 |
| 预测变化样本 | 368 | 45 |
| 类别翻转 | 29 | 2 |
| 投票未变但聚合预测变化 | 25 | 2 |
| LF 冲突 | 0 → 5 | 0 → 0 |
| 概率变化样本 | 466 | 57 |
| 最大概率差的均值 | 0.095178 | 0.079814 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 19.23% |
| 全量 Macro-F1 | 8.14% | 30.09% |

验证集：修复 40 · 退化 1 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 228 | 30 |
| lf_new_nonsexist_appreciation_lex | 72 | 10 |
| lf_new_sexist_negative_opinion_women | 39 | 4 |
| lf_new_sexist_group_generalization | 12 | 1 |
| lf_new_nonsexist_womens_hashtag | 96 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 397c2ae6d7f122d837ddc361c6f5ac804f6e96b12e182fc0a78b1a5ea127f818 | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | 83dab8f3a48ec643e85d8ca91e5a9c8de83f49e124d94895cb9a82abb0d7d52f |
| Snorkel/weak_labels.csv | 3db8c196fd8aa3acb2f0645ceb7d2a908c6fe20b436fbb1c64cbe3e9eb28d6bf | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 |

</details>
