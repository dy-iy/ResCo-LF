# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 944 | 125 |
| LF 覆盖 | 3125 → 3441 | 389 → 424 |
| LF 新增 / 丢失覆盖 | 323 / 7 | 37 / 2 |
| 聚合输出 | 3125 → 3441 | 389 → 424 |
| 新增 / 丢失输出 | 323 / 7 | 37 / 2 |
| 预测变化样本 | 367 | 45 |
| 类别翻转 | 37 | 6 |
| 投票未变但聚合预测变化 | 15 | 2 |
| LF 冲突 | 101 → 132 | 16 → 21 |
| 概率变化样本 | 3033 | 379 |
| 最大概率差的均值 | 0.037646 | 0.038306 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.80% | 33.90% |
| 全量 Macro-F1 | 44.62% | 47.68% |

验证集：修复 35 · 退化 2 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_phrase_lexicon | 41 | 8 |
| lf_neg_diminish_phrase_lex | 6 | 3 |
| lf_pos_appreciation_tail_lexicon | 653 | 82 |
| lf_neg_tail_net_lexicon | 97 | 9 |
| lf_neg_craft_complaint_pattern | 20 | 5 |
| lf_pos_strong_recommend_pattern | 124 | 20 |
| lf_neg_strong_critique_phrases | 88 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bb187fd872e26ff4dc0e1f0092d4305a5e3d76ad5249832aa226c29dd3ae9712 | cd743b83433dc17d795982cf49b6f99bef59f7446b5b49a8587cc26ec7acc217 |
| results/lf_votes.csv | 4187ed6de437f11dbe1970dd992b7329a8bbb7196b2503e66b4f78f5fb9f57b7 | 874f5dba0f71e6377bd0c12cf501966a9ab79d552f4662035ae9d8ff2fbfeb2a |
| Snorkel/weak_labels.csv | ff78e136a2dba75b993c8fb9431ed478a8652161d24b29bfd326b36eb0d71517 | 99b1080e66d7b7f7153896c1ef16921eeb2b762eb224a3e9057de9fc6ac28646 |

</details>
