# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1233 | 157 |
| LF 覆盖 | 2931 → 3409 | 321 → 384 |
| LF 新增 / 丢失覆盖 | 480 / 2 | 63 / 0 |
| 聚合输出 | 2931 → 3409 | 321 → 384 |
| 新增 / 丢失输出 | 480 / 2 | 63 / 0 |
| 预测变化样本 | 498 | 65 |
| 类别翻转 | 16 | 2 |
| 投票未变但聚合预测变化 | 12 | 0 |
| LF 冲突 | 66 → 38 | 8 → 4 |
| 概率变化样本 | 2934 | 334 |
| 最大概率差的均值 | 0.023188 | 0.034925 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.20% | 76.20% |
| 全量 Macro-F1 | 82.81% | 90.64% |

验证集：修复 65 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_chat_markers | 35 | 6 |
| lf_ham_lex_balance | 933 | 119 |
| lf_spam_adult_premium_web | 55 | 10 |
| lf_ham_casual_question | 374 | 44 |
| lf_ham_personal_phone_message | 30 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5cd6c8c5f99791857e33ab4a60833332488ed7e1fccbbc9c1ed82fee1a1783d9 | e886d3bdbbee0b80d135d32f0ec235519dd9cdb127044bcf822de39b8bd4ad04 |
| results/lf_votes.csv | 111b3e4d00301b01788f915a6586e17bd48f60368b443bd02d6b776aad89c817 | afdb5a7aef73ff20b791004f7fd8fdfde15702b5a9dbc3e8f7669bbb8a861604 |
| Snorkel/weak_labels.csv | 8f874152198749a68f5c3fc0adc4e4470b3d48b776eb710b84002592aef2bbac | b66dd289dc5a4e7c666476df1b1417429117966cc234e01240ce12848616f85f |

</details>
