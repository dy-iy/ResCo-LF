# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2803 | 338 |
| LF 覆盖 | 3413 → 4318 | 424 → 539 |
| LF 新增 / 丢失覆盖 | 905 / 0 | 115 / 0 |
| 聚合输出 | 3413 → 4318 | 424 → 539 |
| 新增 / 丢失输出 | 905 / 0 | 115 / 0 |
| 预测变化样本 | 962 | 120 |
| 类别翻转 | 57 | 5 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 147 → 278 | 18 → 33 |
| 概率变化样本 | 3440 | 440 |
| 最大概率差的均值 | 0.062090 | 0.061473 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.46% | 39.62% |
| 全量 Macro-F1 | 43.33% | 51.03% |

验证集：修复 90 · 退化 3 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_accessible_fun_balance | 1232 | 154 |
| lf_neg_execution_balance | 762 | 92 |
| lf_neg_faint_praise | 162 | 18 |
| lf_pos_craft_uplift_balance | 905 | 107 |
| lf_neg_overlong_runtime | 41 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 26f9d11f258242d8671c5cc6556bde695ac350ff5f77d4268fe36c4b055785b3 | 742748126dfb0a415abef66236188657184c5c89b108b985cd936a0647991519 |
| results/lf_votes.csv | 6e0b5d9f4097f3654553a1d18dc3cf8dcbbf786b0567261ba1c67608527fd024 | 28e5f661bd49969d2ae2fb75fe3656a5081a7f342b1f07097743733a54250a02 |
| Snorkel/weak_labels.csv | a8cfd0f4f332c9aece1a4c67d83be4258861a9e29f36f877764af70b2e4fe9cd | 50f3ec5bd9696c18a69afd73ab24f8c4e9f427450cfb981f7df7feb8aee311d0 |

</details>
