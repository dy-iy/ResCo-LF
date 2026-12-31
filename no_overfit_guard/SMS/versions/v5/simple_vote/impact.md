# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 738 | 90 |
| LF 覆盖 | 3409 → 3466 | 384 → 393 |
| LF 新增 / 丢失覆盖 | 69 / 12 | 10 / 1 |
| 聚合输出 | 3380 → 3441 | 383 → 392 |
| 新增 / 丢失输出 | 79 / 18 | 10 / 1 |
| 预测变化样本 | 101 | 11 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 38 → 46 | 4 → 4 |
| 概率变化样本 | 107 | 11 |
| 最大概率差的均值 | 0.011212 | 0.011000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.00% | 78.00% |
| 全量 Macro-F1 | 90.56% | 92.01% |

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
| simple_vote/metrics.json | 4095ed0cdd5e1807f278e273fd2964e12cad94ad786b63c621e44847f5715994 | 1ca8b2cfae4ebce3d9063774a1cb6ff05cbcedf4058cdffe6a0a84b1e1844ba1 |
| results/lf_votes.csv | afdb5a7aef73ff20b791004f7fd8fdfde15702b5a9dbc3e8f7669bbb8a861604 | f31725f2c5d1876b5b8ff979fd9bf1113bb94cbfef5fe4258be30a57196879e8 |
| simple_vote/weak_labels.csv | db763233c54d9041da24dd0a8013c7fd66c352c76f0df376621aa81cb574d41f | 5a61c0ee3277a71c8e16536a9b248180a55fb3fc4133e170758b545df6cf63d8 |

</details>
