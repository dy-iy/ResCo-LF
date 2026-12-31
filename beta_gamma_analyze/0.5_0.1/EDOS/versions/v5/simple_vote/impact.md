# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1103 | 170 |
| LF 覆盖 | 2189 → 3109 | 332 → 462 |
| LF 新增 / 丢失覆盖 | 944 / 24 | 140 / 10 |
| 聚合输出 | 2170 → 3065 | 329 → 456 |
| 新增 / 丢失输出 | 947 / 52 | 140 / 13 |
| 预测变化样本 | 999 | 153 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 46 | 3 → 6 |
| 概率变化样本 | 1002 | 153 |
| 最大概率差的均值 | 0.035750 | 0.038250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.05% | 20.15% |
| 全量 Macro-F1 | 28.09% | 33.69% |

验证集：修复 111 · 退化 9 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 63 | 18 |
| lf_sexist_women_negative_predicate | 81 | 14 |
| lf_sexist_blanket_generalization | 22 | 9 |
| lf_not_sexist_casual_chat_banter | 952 | 133 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6ff40ed732b4fc6ef2f4446a70e2849fbd5139e758123ce42f9cec5c9878d2cf | abf8fabed4594eb6e8f904353f70a506958d4bf9ad8fa1714a0a57806c644553 |
| results/lf_votes.csv | 9c5a9e0b708484e1e7e57ba3805a8cd27b2f201b4335c956fc817242174c4d8b | 42aec6252667e49ee6f8ecdeef3bfc7724c480081c799ffd53539ba7a1982dc8 |
| simple_vote/weak_labels.csv | ef8502826f02a05fb50f5556a2619dea93de1c2abb59bcbe8634df85923b57a0 | 6ccb7d5033fb2f1442abee858c0f14bd1c1895bea328386897d23a4baea197c4 |

</details>
