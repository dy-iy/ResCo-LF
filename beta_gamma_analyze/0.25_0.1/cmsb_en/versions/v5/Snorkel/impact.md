# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 19 | 6 |
| LF 覆盖 | 620 → 631 | 82 → 85 |
| LF 新增 / 丢失覆盖 | 11 / 0 | 3 / 0 |
| 聚合输出 | 620 → 631 | 82 → 85 |
| 新增 / 丢失输出 | 11 / 0 | 3 / 0 |
| 预测变化样本 | 11 | 3 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 2 | 0 → 0 |
| 概率变化样本 | 517 | 75 |
| 最大概率差的均值 | 0.002323 | 0.004546 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.15% | 27.31% |
| 全量 Macro-F1 | 39.73% | 41.11% |

验证集：修复 3 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_quote_equality_wisdom | 17 | 5 |
| lf_new_sexist_gender_trait_stereotype | 2 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a8183fe47bdb756b0e053201e75c75eca873651c9af8cb5046907f71a3b6d676 | 4fa92e201b1369787b945ec0aaa21b1822cfc09c4f2a156c3a927c07224e285d |
| results/lf_votes.csv | eedf8c499cdfd36fb1964e524a4fab98f5cc03eefa1b91863174cfc430bcc450 | 36eb75fe15af5e003898aa032a4011f1a2b34a95197e56c3cbd700d56443f195 |
| Snorkel/weak_labels.csv | bdfb01848625080212fd3551fb77a7adce01a1a8fca2490f555c392526ec3fba | f8b1386e1afef87751532d80c46b1200a25b41b7de6ead9ec5f7bc5ed5d030e8 |

</details>
