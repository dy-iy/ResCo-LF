# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 516 | 81 |
| LF 覆盖 | 2970 → 3125 | 364 → 389 |
| LF 新增 / 丢失覆盖 | 159 / 4 | 29 / 4 |
| 聚合输出 | 2970 → 3125 | 364 → 389 |
| 新增 / 丢失输出 | 159 / 4 | 29 / 4 |
| 预测变化样本 | 181 | 36 |
| 类别翻转 | 18 | 3 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 74 → 101 | 14 → 16 |
| 概率变化样本 | 2691 | 342 |
| 最大概率差的均值 | 0.020361 | 0.025541 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.64% | 30.80% |
| 全量 Macro-F1 | 42.20% | 44.62% |

验证集：修复 25 · 退化 2 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_balance_twist | 10 | 4 |
| lf_pos_praise_pattern_v2 | 1 | 4 |
| lf_pos_tempered_praise | 23 | 8 |
| lf_pos_phrase_lexicon | 376 | 45 |
| lf_neg_overlong_static | 47 | 11 |
| lf_neg_diminish_phrase_lex | 79 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0d41bdc7d73a0757b52170e5df8c37311bf01cee88aaaf1bf786a8a0a078443f | bb187fd872e26ff4dc0e1f0092d4305a5e3d76ad5249832aa226c29dd3ae9712 |
| results/lf_votes.csv | 78ad407f60764b8a3e6fca09b0e33babadaff50ba449fbe57cc5a706369f164f | 4187ed6de437f11dbe1970dd992b7329a8bbb7196b2503e66b4f78f5fb9f57b7 |
| Snorkel/weak_labels.csv | 7eb9884b4f2b76227e9b2a1679030120d283396c6f0aba0ccfd82e4cda43a825 | ff78e136a2dba75b993c8fb9431ed478a8652161d24b29bfd326b36eb0d71517 |

</details>
