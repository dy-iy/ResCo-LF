# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 836 | 105 |
| LF 覆盖 | 2532 → 2551 | 291 → 293 |
| LF 新增 / 丢失覆盖 | 250 / 231 | 35 / 33 |
| 聚合输出 | 2532 → 2551 | 291 → 293 |
| 新增 / 丢失输出 | 250 / 231 | 35 / 33 |
| 预测变化样本 | 525 | 71 |
| 类别翻转 | 44 | 3 |
| 投票未变但聚合预测变化 | 5 | 1 |
| LF 冲突 | 31 → 43 | 5 → 4 |
| 概率变化样本 | 2606 | 306 |
| 最大概率差的均值 | 0.032754 | 0.034964 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.88% | 23.38% |
| 全量 Macro-F1 | 33.18% | 35.82% |

验证集：修复 33 · 退化 17 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 294 | 41 |
| lf_pos_acclaim_pattern | 42 | 7 |
| lf_pos_craft_lexicon | 236 | 32 |
| lf_pos_watchable_praise | 123 | 17 |
| lf_neg_net_lexicon_weighted | 68 | 7 |
| lf_neg_quality_negation | 112 | 13 |
| lf_neg_dismissive_verdict | 29 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b70a1dc5139702ca3db7fd68c4b5b869acc08bdbc9866eb7cacfa15b4ba79ac5 | c0531f749bd43c07c6ce70cfe116ee8da9540832c9f6587e2845ea88d5d65afd |
| results/lf_votes.csv | 9d98865a23fb82c882fa271c754013b1cd489c6586965ab80b16031994607f9d | 139fcc3dc8d5ef54ff10a9571c4ce5acd01240330a5347f65cc24f215acd5dcf |
| Snorkel/weak_labels.csv | cefc746caad2c6966e8b4478b7964e4681be85049649409d6fbcdae85436e728 | 6642f0687a73dbcfd9aad31b21c0948aa321ccd73c0134def9a563186b258399 |

</details>
