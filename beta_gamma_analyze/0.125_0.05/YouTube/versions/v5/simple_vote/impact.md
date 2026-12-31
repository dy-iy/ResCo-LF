# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 197 | 16 |
| LF 覆盖 | 1171 → 1189 | 100 → 103 |
| LF 新增 / 丢失覆盖 | 18 / 0 | 3 / 0 |
| 聚合输出 | 1151 → 1170 | 98 → 102 |
| 新增 / 丢失输出 | 19 / 0 | 4 / 0 |
| 预测变化样本 | 19 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 28 → 29 | 2 → 2 |
| 概率变化样本 | 20 | 4 |
| 最大概率差的均值 | 0.005635 | 0.013889 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.83% | 84.17% |
| 全量 Macro-F1 | 88.39% | 90.72% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_my_content_cta_spam | 184 | 12 |
| lf_allcaps_engagement_bait_spam | 24 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f06d20cf4226d71d634e18b12867152a3ca66cbff74ba4fa50e5f3c7f5a84d3f | bde117ff784f6fb072b163e5ce5e88fa369037bd00e686d50303799b1e08f981 |
| results/lf_votes.csv | a1caedbc618e1d5311c83bf89e45376d714ba38ca854085caeb9f8686d51e48c | df1b29ea99082088f175bc23d88bd62b6758c7abc334f72f7b3ab98ca074101c |
| simple_vote/weak_labels.csv | 7760d7e582b4ed8a66458452916a4b3d2d6a32bc19f13c64cda8153fb904c8d8 | 0849941459f60904cfc26e6965ceb8b0f64cd83204ee9cffb4074a54bcb885c5 |

</details>
