# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 738 | 90 |
| LF 覆盖 | 3409 → 3466 | 384 → 393 |
| LF 新增 / 丢失覆盖 | 69 / 12 | 10 / 1 |
| 聚合输出 | 3409 → 3466 | 384 → 393 |
| 新增 / 丢失输出 | 69 / 12 | 10 / 1 |
| 预测变化样本 | 95 | 11 |
| 类别翻转 | 14 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 38 → 46 | 4 → 4 |
| 概率变化样本 | 1705 | 213 |
| 最大概率差的均值 | 0.009339 | 0.007680 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.20% | 78.20% |
| 全量 Macro-F1 | 90.64% | 92.09% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_free_offer | 74 | 9 |
| lf_spam_disclosure_footer | 22 | 3 |
| lf_ham_plan_arrangement | 151 | 26 |
| lf_ham_abbrev_informal | 363 | 42 |
| lf_ham_emotion_personal | 202 | 24 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e886d3bdbbee0b80d135d32f0ec235519dd9cdb127044bcf822de39b8bd4ad04 | 6ee1a852e00b222988226e466ec0b2e87047baf00d86179a334232085a48981f |
| results/lf_votes.csv | afdb5a7aef73ff20b791004f7fd8fdfde15702b5a9dbc3e8f7669bbb8a861604 | f31725f2c5d1876b5b8ff979fd9bf1113bb94cbfef5fe4258be30a57196879e8 |
| Snorkel/weak_labels.csv | b66dd289dc5a4e7c666476df1b1417429117966cc234e01240ce12848616f85f | 7aa23ef4913f9b0491c0129a6842645495f7125f237e4a47d5fbd97c9ecd2def |

</details>
