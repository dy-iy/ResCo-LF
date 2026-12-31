# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1233 | 157 |
| LF 覆盖 | 2931 → 3409 | 321 → 384 |
| LF 新增 / 丢失覆盖 | 480 / 2 | 63 / 0 |
| 聚合输出 | 2891 → 3380 | 317 → 383 |
| 新增 / 丢失输出 | 494 / 5 | 67 / 1 |
| 预测变化样本 | 500 | 69 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 66 → 38 | 8 → 4 |
| 概率变化样本 | 520 | 73 |
| 最大概率差的均值 | 0.055903 | 0.071000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.40% | 76.00% |
| 全量 Macro-F1 | 82.10% | 90.56% |

验证集：修复 68 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | b9b9ce2e888c166d29317ee7138645c457dc77a2a720dd4fb6f80a3ca3eec8f8 | 4095ed0cdd5e1807f278e273fd2964e12cad94ad786b63c621e44847f5715994 |
| results/lf_votes.csv | 111b3e4d00301b01788f915a6586e17bd48f60368b443bd02d6b776aad89c817 | afdb5a7aef73ff20b791004f7fd8fdfde15702b5a9dbc3e8f7669bbb8a861604 |
| simple_vote/weak_labels.csv | ca058545b3440944665191c881a08e04b439633ef9db5468b395685608890a8c | db763233c54d9041da24dd0a8013c7fd66c352c76f0df376621aa81cb574d41f |

</details>
