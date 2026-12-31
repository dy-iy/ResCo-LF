# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1077 | 139 |
| LF 覆盖 | 3583 → 3969 | 469 → 516 |
| LF 新增 / 丢失覆盖 | 418 / 32 | 51 / 4 |
| 聚合输出 | 3500 → 3845 | 454 → 499 |
| 新增 / 丢失输出 | 440 / 95 | 56 / 11 |
| 预测变化样本 | 544 | 69 |
| 类别翻转 | 9 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 135 → 215 | 18 → 29 |
| 概率变化样本 | 571 | 72 |
| 最大概率差的均值 | 0.031598 | 0.032347 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.08% | 37.84% |
| 全量 Macro-F1 | 46.71% | 51.13% |

验证集：修复 47 · 退化 7 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_concessive_verdict | 204 | 32 |
| lf_negative_pace_slog | 653 | 92 |
| lf_negative_absence_deficit | 174 | 20 |
| lf_negative_dismissive_snark | 41 | 5 |
| lf_positive_performance_charisma | 150 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4ed849651f31d94c8f95150f1046ba0b563d1b196a131e3acf1fb5cb71f1fcf2 | 881023493eb1c87ede979a6f2911ee2f67912af85f4cc9f43101feba8a2ad236 |
| results/lf_votes.csv | 8334ec4459851f5fdd602ded9c3e772f0211d72a675708661193d34c2603aad5 | 1a86aadadffa1c928329882ce0f80750077118eac2e3e8e7327cdebb94f1f693 |
| simple_vote/weak_labels.csv | bab4ef2f56d188d36f3b192629fd7579c975390cafda6d36f3eb58f4715d349b | ab356ef30e90176add112d8eef9be00ba4be8806a5a4f49a029ce3b99b9ff0c5 |

</details>
