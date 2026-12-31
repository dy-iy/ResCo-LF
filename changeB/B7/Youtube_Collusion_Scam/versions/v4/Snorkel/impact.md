# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 176 | 74 |
| LF 覆盖 | 618 → 629 | 209 → 219 |
| LF 新增 / 丢失覆盖 | 26 / 15 | 14 / 4 |
| 聚合输出 | 618 → 629 | 209 → 219 |
| 新增 / 丢失输出 | 26 / 15 | 14 / 4 |
| 预测变化样本 | 41 | 18 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 4 | 1 → 2 |
| 概率变化样本 | 321 | 118 |
| 最大概率差的均值 | 0.016765 | 0.028836 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.88% | 70.45% |
| 全量 Macro-F1 | 80.16% | 82.84% |

验证集：修复 13 · 退化 2 · 新增误标 1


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
| Snorkel/metrics.json | b3f7de07ff687d5e0e48a377e51d9e7afe9c66f83a416292679052ffdbecbe5e | e6ab128943756558cd1b2ae224b6005e9efc148d0900f8e56d2e85fb402acd56 |
| results/lf_votes.csv | 3666348d4140a5bb329ff93a2a3b07553291853283ce4198d8cdf55767016bc0 | c8ba2644f52b3144e4550fb59e1d439611bdfcdd571ba3bcebbcc2ca7d9fb7f1 |
| Snorkel/weak_labels.csv | 1d376d5488a72e1baa6893ca1b7161112fde5a665180fe81108daae9d6156b8f | 75ff24fd5008422cd50514f64ce08077b8353455577e5bece2f9732fd841f427 |

</details>
