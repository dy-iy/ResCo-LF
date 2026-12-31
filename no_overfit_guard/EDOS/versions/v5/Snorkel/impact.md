# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 244 | 30 |
| LF 覆盖 | 2356 → 2524 | 340 → 356 |
| LF 新增 / 丢失覆盖 | 169 / 1 | 20 / 4 |
| 聚合输出 | 2356 → 2524 | 340 → 356 |
| 新增 / 丢失输出 | 169 / 1 | 20 / 4 |
| 预测变化样本 | 210 | 26 |
| 类别翻转 | 40 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 27 → 34 | 3 → 3 |
| 概率变化样本 | 2525 | 360 |
| 最大概率差的均值 | 0.003339 | 0.002704 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 14.45% | 15.15% |
| 全量 Macro-F1 | 16.84% | 17.77% |

验证集：修复 14 · 退化 0 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_news_citation_neutral_0 | 2 | 4 |
| lf_add_sexual_objectification_1 | 60 | 5 |
| lf_add_gender_hostility_stereotype_1 | 81 | 8 |
| lf_add_positive_female_mention_0 | 75 | 11 |
| lf_add_group_neg_stereotype_1 | 27 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e2bde8afd7c099aa0c2b755b9a5e78e735fb863945f1fe7c09fc32f555345125 | e774bcbabcccc58487200b31199fb787c73c628d81ec0f94238fde222d1f22a9 |
| results/lf_votes.csv | c60afa1c3eb653828a4f07db6263b23d58f4388b2b375a782683c95aa5da5646 | 7e194d652d8d6d05146608f05f44ccef972c0621d13a3efccabb4a2ea7181e43 |
| Snorkel/weak_labels.csv | c81922aa11a3e67473f20b52e1852c80525bf804a5de9ef37a95a96d59f7444f | 3551258fbc69ee6ca3b821802875e1b1d94381e166b17b401d794eb34a48b98d |

</details>
