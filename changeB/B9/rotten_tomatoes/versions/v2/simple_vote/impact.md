# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2434 | 280 |
| LF 覆盖 | 717 → 2532 | 78 → 291 |
| LF 新增 / 丢失覆盖 | 1849 / 34 | 217 / 4 |
| 聚合输出 | 709 → 2508 | 78 → 287 |
| 新增 / 丢失输出 | 1842 / 43 | 214 / 5 |
| 预测变化样本 | 1891 | 221 |
| 类别翻转 | 6 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 31 | 0 → 5 |
| 概率变化样本 | 1895 | 222 |
| 最大概率差的均值 | 0.111277 | 0.105008 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 21.69% |
| 全量 Macro-F1 | 10.85% | 32.99% |

验证集：修复 171 · 退化 2 · 新增误标 45


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_critical_praise | 4 | 2 |
| lf_positive_audience_appeal | 17 | 5 |
| lf_negative_critical_pan | 45 | 6 |
| lf_pos_lexicon_balance | 1612 | 186 |
| lf_neg_lexicon_balance | 592 | 62 |
| lf_pos_acclaim_pattern | 314 | 44 |
| lf_neg_comedy_weak | 27 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 28f19297a17e90b87b6f67a4243977d63f3f3f0f7c29e880e607fccfb47c562b | 218bdbddc266b917f4157328e1c7b54857fa79558d4642ae7be00e09a6f22e6c |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | 9d98865a23fb82c882fa271c754013b1cd489c6586965ab80b16031994607f9d |
| simple_vote/weak_labels.csv | bff0e27506a3b336e92e68427d29e74afea879853cc33b788068daa957653e50 | d328eaf5e229b39b76a97c27c6167c25c192447f84fa10583ae7865e385d3e9b |

</details>
