# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 197 | 16 |
| LF 覆盖 | 1171 → 1189 | 100 → 103 |
| LF 新增 / 丢失覆盖 | 18 / 0 | 3 / 0 |
| 聚合输出 | 1171 → 1189 | 100 → 103 |
| 新增 / 丢失输出 | 18 / 0 | 3 / 0 |
| 预测变化样本 | 101 | 4 |
| 类别翻转 | 83 | 1 |
| 投票未变但聚合预测变化 | 83 | 1 |
| LF 冲突 | 28 → 29 | 2 → 2 |
| 概率变化样本 | 1006 | 83 |
| 最大概率差的均值 | 0.037069 | 0.046806 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.00% | 81.67% |
| 全量 Macro-F1 | 86.65% | 87.51% |

验证集：修复 3 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_my_content_cta_spam | 184 | 12 |
| lf_allcaps_engagement_bait_spam | 24 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 447bf54464106b5c152da518b32159c8d55a32040f7b60e51cea4c8318c5d582 | 9e95af820d327c2e24d8bd7025477429dd2b0a219133ad3b850cf3d5039ebcab |
| results/lf_votes.csv | a1caedbc618e1d5311c83bf89e45376d714ba38ca854085caeb9f8686d51e48c | df1b29ea99082088f175bc23d88bd62b6758c7abc334f72f7b3ab98ca074101c |
| Snorkel/weak_labels.csv | 3eb2ec14bf9ef21e8e89915fe3bc3e5603b096cedb46dc9c998e42fc5306bab4 | 3135abe812eb50236a2b05cbbfbbe7c2be96b92110e71345c818d6941c1e7223 |

</details>
