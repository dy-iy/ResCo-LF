# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 387 | 53 |
| LF 覆盖 | 127 → 474 | 14 → 64 |
| LF 新增 / 丢失覆盖 | 347 / 0 | 50 / 0 |
| 聚合输出 | 127 → 474 | 14 → 64 |
| 新增 / 丢失输出 | 347 / 0 | 50 / 0 |
| 预测变化样本 | 376 | 52 |
| 类别翻转 | 29 | 2 |
| 投票未变但聚合预测变化 | 26 | 2 |
| LF 冲突 | 0 → 9 | 0 → 0 |
| 概率变化样本 | 474 | 64 |
| 最大概率差的均值 | 0.102295 | 0.095371 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 20.00% |
| 全量 Macro-F1 | 8.14% | 31.71% |

验证集：修复 42 · 退化 1 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_link_gender_topic | 182 | 24 |
| lf_sexist_group_negative | 48 | 6 |
| lf_nonsexist_women_appreciation | 141 | 19 |
| lf_sexist_disdain_pattern | 21 | 6 |
| lf_nonsexist_individual_insult | 43 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 397c2ae6d7f122d837ddc361c6f5ac804f6e96b12e182fc0a78b1a5ea127f818 | 39fc1ad2223afa1c0c80f5f78c6774ecad5f901d5bbad96440bd71ee93da5408 |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | b04834826659a808f16b66d44f7ad039def4f2859bd32fd3409ebba6dba84863 |
| Snorkel/weak_labels.csv | 3db8c196fd8aa3acb2f0645ceb7d2a908c6fe20b436fbb1c64cbe3e9eb28d6bf | 38ec666c6926d20a6dcd2869e1fd6d55d604c5ae5e4ded5adbd8d554e54d0c16 |

</details>
