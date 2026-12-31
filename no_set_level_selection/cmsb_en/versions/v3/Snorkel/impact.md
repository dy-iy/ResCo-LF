# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 205 | 33 |
| LF 覆盖 | 578 → 726 | 75 → 93 |
| LF 新增 / 丢失覆盖 | 154 / 6 | 23 / 5 |
| 聚合输出 | 578 → 726 | 75 → 93 |
| 新增 / 丢失输出 | 154 / 6 | 23 / 5 |
| 预测变化样本 | 166 | 30 |
| 类别翻转 | 6 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 13 → 19 | 1 → 1 |
| 概率变化样本 | 521 | 76 |
| 最大概率差的均值 | 0.028578 | 0.038097 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.23% | 28.85% |
| 全量 Macro-F1 | 37.21% | 42.49% |

验证集：修复 12 · 退化 0 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_url_report | 7 | 3 |
| lf_nonsexist_womensday_tag | 5 | 4 |
| lf_nonsexist_mkr_topic | 117 | 16 |
| lf_sexist_female_condition | 71 | 10 |
| lf_sexist_gender_inferiority | 13 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d5532b686269f47978bd5df165e88208dadc1f3d6b2632a68f51c93f06811a2f | cdd0a1f36fcc9a61f242bd4d29ef167a8c78d84f129c0925fb79dd312e3236cd |
| results/lf_votes.csv | 33142bec8b30af3474c6eab56842bf31efbad7bb9f083470cd06448af353a5d8 | 4ea84bedf52026ae2dfc14947bbaf619ec738f47d1cb94a659f76b00c1f9fbee |
| Snorkel/weak_labels.csv | 02f847ef69cab475602c28d4bf85bffdfa3fba8740b2ba0fa8b9d025c5cee128 | ef25b6b928f763df78d2d9b485954b89ef66f29259e9d8ba918c16c6d7b4c676 |

</details>
