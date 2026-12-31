# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 19 | 6 |
| LF 覆盖 | 620 → 631 | 82 → 85 |
| LF 新增 / 丢失覆盖 | 11 / 0 | 3 / 0 |
| 聚合输出 | 619 → 630 | 82 → 85 |
| 新增 / 丢失输出 | 11 / 0 | 3 / 0 |
| 预测变化样本 | 11 | 3 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 2 | 0 → 0 |
| 概率变化样本 | 11 | 3 |
| 最大概率差的均值 | 0.003017 | 0.005769 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.38% | 31.54% |
| 全量 Macro-F1 | 45.66% | 46.96% |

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
| simple_vote/metrics.json | 75c1da98ed14bfccfc6c2ef271548717a0e9d7bbaeb2b38afec0be68104ccdaa | 3694820bda3b4bd7a1b63b8ab6ec3a085d91f901d1e27ad0915edf3c4cad07a8 |
| results/lf_votes.csv | eedf8c499cdfd36fb1964e524a4fab98f5cc03eefa1b91863174cfc430bcc450 | 36eb75fe15af5e003898aa032a4011f1a2b34a95197e56c3cbd700d56443f195 |
| simple_vote/weak_labels.csv | 91cdc170aedcd6395c5ff7365356fadb96272adcdc19a20231cf1e0ebd0cc315 | 7d18b5221eb9d06c9b924d91dd87fb26960f0d49e94f6c97213eebedabaf422a |

</details>
