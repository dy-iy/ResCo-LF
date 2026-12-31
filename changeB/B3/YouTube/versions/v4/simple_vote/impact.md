# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 612 | 67 |
| LF 覆盖 | 967 → 1119 | 83 → 99 |
| LF 新增 / 丢失覆盖 | 182 / 30 | 17 / 1 |
| 聚合输出 | 952 → 1102 | 82 → 98 |
| 新增 / 丢失输出 | 189 / 39 | 17 / 1 |
| 预测变化样本 | 228 | 18 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 18 → 19 | 1 → 1 |
| 概率变化样本 | 229 | 18 |
| 最大概率差的均值 | 0.067023 | 0.075000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.67% | 80.83% |
| 全量 Macro-F1 | 78.85% | 88.39% |

验证集：修复 17 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 145 | 18 |
| lf_short_no_promo_ham | 250 | 37 |
| lf_directed_search_promo_spam | 259 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 519ff4a78a7d08622d920a523873a593c22c867b33d92a9d9c85eda7028ffd82 | 8f33a0a7133ae8b1fb3e8d527a17d0615d7866f9ea43a0d4de284ae63f1e9ba5 |
| results/lf_votes.csv | 3dd3ad01674c82a0df971c8d1cfe74db3c6de7f8d96718469914d71c7eb1f77d | 5baea4acfca697bba82c983d05cd565a0f7cc176dfb915add180c9a84d25e5ed |
| simple_vote/weak_labels.csv | 173e2d496428bfb61ad7dac02b5de5ac16d105264ce60a0a3e7ea7b4ce51670c | 05f2efa237bceb60cadfa9da5ef1ebb6e5503144d2e11ff0f2510f7e3211d769 |

</details>
