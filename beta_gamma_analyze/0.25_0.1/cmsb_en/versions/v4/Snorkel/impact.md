# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 73 | 18 |
| LF 覆盖 | 632 → 620 | 85 → 82 |
| LF 新增 / 丢失覆盖 | 13 / 25 | 6 / 9 |
| 聚合输出 | 632 → 620 | 85 → 82 |
| 新增 / 丢失输出 | 13 / 25 | 6 / 9 |
| 预测变化样本 | 44 | 15 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 2 | 0 → 0 |
| 概率变化样本 | 613 | 88 |
| 最大概率差的均值 | 0.022765 | 0.035830 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.38% | 26.15% |
| 全量 Macro-F1 | 38.14% | 39.73% |

验证集：修复 6 · 退化 4 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 12 | 4 |
| lf_new_nonsexist_realitytv_comment | 22 | 5 |
| lf_new_sexist_disclaimer_claim | 16 | 4 |
| lf_new_sexist_men_negative_gen | 2 | 2 |
| lf_new_sexist_women_negative_gen | 26 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 829d3a0f6c1402a6dba8daacf640e9d6c8f1de8ec2a5d0676c50ed7dde574425 | a8183fe47bdb756b0e053201e75c75eca873651c9af8cb5046907f71a3b6d676 |
| results/lf_votes.csv | ce1fc5fb83809bd10e854956efe4efe816a7150aa1029ba562417513562800a1 | eedf8c499cdfd36fb1964e524a4fab98f5cc03eefa1b91863174cfc430bcc450 |
| Snorkel/weak_labels.csv | 89de950d50d9a53ee63f408ec6c24749b5ca753c1c903a8ab509caa98a21ce95 | bdfb01848625080212fd3551fb77a7adce01a1a8fca2490f555c392526ec3fba |

</details>
