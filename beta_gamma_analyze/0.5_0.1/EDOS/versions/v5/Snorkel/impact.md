# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1103 | 170 |
| LF 覆盖 | 2189 → 3109 | 332 → 462 |
| LF 新增 / 丢失覆盖 | 944 / 24 | 140 / 10 |
| 聚合输出 | 2189 → 3109 | 332 → 462 |
| 新增 / 丢失输出 | 944 / 24 | 140 / 10 |
| 预测变化样本 | 1051 | 165 |
| 类别翻转 | 83 | 15 |
| 投票未变但聚合预测变化 | 54 | 11 |
| LF 冲突 | 20 → 46 | 3 → 6 |
| 概率变化样本 | 3086 | 465 |
| 最大概率差的均值 | 0.014563 | 0.016002 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.95% | 17.50% |
| 全量 Macro-F1 | 15.80% | 23.21% |

验证集：修复 118 · 退化 7 · 新增误标 37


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
| Snorkel/metrics.json | 5d53fb492e2084fa6f61467e13e7d2e3e1ffcfd61746605606579d9ed6c6a7f7 | dc2e5a3503253420ea5bc3ca52965eecb15da88bcb120ab8787fa61c78d6eaba |
| results/lf_votes.csv | 9c5a9e0b708484e1e7e57ba3805a8cd27b2f201b4335c956fc817242174c4d8b | 42aec6252667e49ee6f8ecdeef3bfc7724c480081c799ffd53539ba7a1982dc8 |
| Snorkel/weak_labels.csv | f7851de26b4cb7fd0b480667c12af211d036a96fcf072c4ce4e9e374598d6694 | 96afa5dc0cb7c4631fb4044244b5f07892a5e2aa8f9a7e850d0e8675cbade4a5 |

</details>
