# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 97 | 21 |
| LF 覆盖 | 6494 → 6487 | 853 → 857 |
| LF 新增 / 丢失覆盖 | 7 / 14 | 5 / 1 |
| 聚合输出 | 6356 → 6348 | 830 → 835 |
| 新增 / 丢失输出 | 12 / 20 | 8 / 3 |
| 预测变化样本 | 32 | 11 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 224 → 222 | 30 → 27 |
| 概率变化样本 | 34 | 11 |
| 最大概率差的均值 | 0.001266 | 0.003394 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.60% | 56.74% |
| 全量 Macro-F1 | 55.35% | 56.87% |

验证集：修复 3 · 退化 1 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_non_scam_team_culture_lex | 80 | 15 |
| lf_scam_income_scheme_lex_balance | 13 | 4 |
| lf_scam_hype_no_requirements_struct | 11 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 99c289e14aa94075c76c379ca902a4ef708f7e131fb9bfcb3c45dddb9e0f8351 | b22c626aad21cd4c5e5bb9ee96ed87a6ec15779a8fa8bc123510a6588f612232 |
| results/lf_votes.csv | 144b5c7972a3c2e1ec097e7a73de313cd577a0ccde1e2898d0369f17189e2f5a | 7b1f54aab412a5e407e9621999f3c83d8b4fd449e248d9b3bb6546806fab4de4 |
| simple_vote/weak_labels.csv | 30c4a549fb5f3dd58b7d60ddacfbb72a0787336e7e94fdfe9761c06df80513b5 | 131fefc36f824c5a03e9e1f2a4399fd4f873d2faa5bccbf4a981460a5e65215c |

</details>
