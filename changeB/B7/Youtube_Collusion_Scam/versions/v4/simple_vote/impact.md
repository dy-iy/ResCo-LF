# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 176 | 74 |
| LF 覆盖 | 618 → 629 | 209 → 219 |
| LF 新增 / 丢失覆盖 | 26 / 15 | 14 / 4 |
| 聚合输出 | 614 → 626 | 209 → 218 |
| 新增 / 丢失输出 | 27 / 15 | 14 / 5 |
| 预测变化样本 | 42 | 19 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 4 | 1 → 2 |
| 概率变化样本 | 46 | 19 |
| 最大概率差的均值 | 0.017516 | 0.030844 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.88% | 70.13% |
| 全量 Macro-F1 | 80.16% | 82.62% |

验证集：修复 13 · 退化 3 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 85 | 28 |
| lf_market_cycle_technical_zero | 101 | 52 |
| lf_creator_banter_no_pitch_zero | 23 | 12 |
| lf_crypto_skeptic_debate_zero | 8 | 6 |
| lf_risk_caution_lexicon_zero | 14 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c75e6aea124fb3a2a5a0f115c2ddf45ff852723b4f9dbf3edb077136abecc30e | 1d1bc14c75ae513f90b4b09da4f1a716e64b54f7285b24418dd3bb47f8c1e33f |
| results/lf_votes.csv | 3666348d4140a5bb329ff93a2a3b07553291853283ce4198d8cdf55767016bc0 | c8ba2644f52b3144e4550fb59e1d439611bdfcdd571ba3bcebbcc2ca7d9fb7f1 |
| simple_vote/weak_labels.csv | 699d06b418b774b25596ee3c4a6f58fd17c5617ca2dfb9b4cbc63219912c6e2c | ca6fe6a96b82a1feb3b0f3c3f9a4e873cd5844936aaa6315018f66938d833b03 |

</details>
