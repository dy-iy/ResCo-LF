# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 668 | 83 |
| LF 覆盖 | 127 → 744 | 14 → 93 |
| LF 新增 / 丢失覆盖 | 617 / 0 | 79 / 0 |
| 聚合输出 | 127 → 744 | 14 → 93 |
| 新增 / 丢失输出 | 617 / 0 | 79 / 0 |
| 预测变化样本 | 639 | 81 |
| 类别翻转 | 22 | 2 |
| 投票未变但聚合预测变化 | 18 | 2 |
| LF 冲突 | 0 → 4 | 0 → 0 |
| 概率变化样本 | 744 | 93 |
| 最大概率差的均值 | 0.173051 | 0.152348 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 26.54% |
| 全量 Macro-F1 | 8.14% | 37.17% |

验证集：修复 59 · 退化 1 · 新增误标 22


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_url_context | 341 | 39 |
| lf_nonsexist_women_positive | 271 | 35 |
| lf_nonsexist_tv_banter | 117 | 15 |
| lf_sexist_group_negative | 54 | 6 |
| lf_sexist_role_stereotype | 9 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 397c2ae6d7f122d837ddc361c6f5ac804f6e96b12e182fc0a78b1a5ea127f818 | a11d9cf44784a565c6d9ce517cf015d247ac28c09f25660bfd644942a8112c74 |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | 5a60ad33739446cabb08da8e4b8a6d62a1a3a3c743264f508cecd62f077c0cb2 |
| Snorkel/weak_labels.csv | 3db8c196fd8aa3acb2f0645ceb7d2a908c6fe20b436fbb1c64cbe3e9eb28d6bf | 83d489f1c1f5c2763b10e926ef26216aab4c4bbd5ba82662da4e2ac58b611af7 |

</details>
