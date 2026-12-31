# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 73 | 18 |
| LF 覆盖 | 632 → 620 | 85 → 82 |
| LF 新增 / 丢失覆盖 | 13 / 25 | 6 / 9 |
| 聚合输出 | 623 → 619 | 85 → 82 |
| 新增 / 丢失输出 | 22 / 26 | 6 / 9 |
| 预测变化样本 | 49 | 15 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 2 | 0 → 0 |
| 概率变化样本 | 49 | 15 |
| 最大概率差的均值 | 0.013577 | 0.028846 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.23% | 30.38% |
| 全量 Macro-F1 | 42.78% | 45.66% |

验证集：修复 6 · 退化 3 · 新增误标 0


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
| simple_vote/metrics.json | 8e6d616c11bf5d00113d80fa8c760928ce0089a9d24b7ce7a5e29efd96b3f5a4 | 75c1da98ed14bfccfc6c2ef271548717a0e9d7bbaeb2b38afec0be68104ccdaa |
| results/lf_votes.csv | ce1fc5fb83809bd10e854956efe4efe816a7150aa1029ba562417513562800a1 | eedf8c499cdfd36fb1964e524a4fab98f5cc03eefa1b91863174cfc430bcc450 |
| simple_vote/weak_labels.csv | 2b63bd77a2985b0fa5916bd496de3add00738ef7cfe7817a14d61796ec9006b8 | 91cdc170aedcd6395c5ff7365356fadb96272adcdc19a20231cf1e0ebd0cc315 |

</details>
