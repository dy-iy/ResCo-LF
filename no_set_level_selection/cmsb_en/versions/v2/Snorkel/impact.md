# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 502 | 65 |
| LF 覆盖 | 127 → 578 | 14 → 75 |
| LF 新增 / 丢失覆盖 | 451 / 0 | 61 / 0 |
| 聚合输出 | 127 → 578 | 14 → 75 |
| 新增 / 丢失输出 | 451 / 0 | 61 / 0 |
| 预测变化样本 | 481 | 63 |
| 类别翻转 | 30 | 2 |
| 投票未变但聚合预测变化 | 26 | 2 |
| LF 冲突 | 0 → 13 | 0 → 1 |
| 概率变化样本 | 578 | 75 |
| 最大概率差的均值 | 0.116222 | 0.102381 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 24.23% |
| 全量 Macro-F1 | 8.14% | 37.21% |

验证集：修复 53 · 退化 1 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_url_report | 229 | 27 |
| lf_sexist_dislike_female_role | 117 | 20 |
| lf_nonsexist_womensday_tag | 188 | 24 |
| lf_nonsexist_woman_appreciation | 70 | 10 |
| lf_sexist_generalized_inability | 25 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 397c2ae6d7f122d837ddc361c6f5ac804f6e96b12e182fc0a78b1a5ea127f818 | d5532b686269f47978bd5df165e88208dadc1f3d6b2632a68f51c93f06811a2f |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | 33142bec8b30af3474c6eab56842bf31efbad7bb9f083470cd06448af353a5d8 |
| Snorkel/weak_labels.csv | 3db8c196fd8aa3acb2f0645ceb7d2a908c6fe20b436fbb1c64cbe3e9eb28d6bf | 02f847ef69cab475602c28d4bf85bffdfa3fba8740b2ba0fa8b9d025c5cee128 |

</details>
