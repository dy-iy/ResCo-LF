# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 503 | 82 |
| LF 覆盖 | 2244 → 2607 | 353 → 405 |
| LF 新增 / 丢失覆盖 | 386 / 23 | 60 / 8 |
| 聚合输出 | 2232 → 2579 | 349 → 400 |
| 新增 / 丢失输出 | 386 / 39 | 61 / 10 |
| 预测变化样本 | 425 | 71 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 31 | 4 → 5 |
| 概率变化样本 | 425 | 71 |
| 最大概率差的均值 | 0.015155 | 0.017750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.75% | 16.90% |
| 全量 Macro-F1 | 29.85% | 31.30% |

验证集：修复 26 · 退化 3 · 新增误标 35


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 12 | 4 |
| lf_sexist_dehumanize_violence | 17 | 6 |
| lf_sexist_women_overgeneralization | 31 | 6 |
| lf_not_sexist_advice_reassurance | 76 | 12 |
| lf_sexist_ideology_objectification | 372 | 54 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0997bd257620af46d9f74046c2455ac52ff4bacced93810828e3ee51b9b4dbe3 | 988d94d1f9e93375ffb13bd52c5a65b06e56984e31e5ea59105df3566a520459 |
| results/lf_votes.csv | 7b725e363dd7ea1ab75a8fc2dacabc1ea7b5d691d02504aecbbf5a95dc6d564b | 5f57b38e4c3e12cc0a61f8db8e80b40f38729cc8bf76159c47fccc7a966d8992 |
| simple_vote/weak_labels.csv | 4e91eb74a22023df9617973ec59cf45fa339bac85eacfa2baf557d46b5842bb4 | 81593550d7454106ebce5acbc93ed3cc6bec0072f202add29098eb9d620aa161 |

</details>
