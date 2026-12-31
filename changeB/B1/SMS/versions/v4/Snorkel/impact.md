# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2431 | 258 |
| LF 覆盖 | 875 → 2989 | 98 → 318 |
| LF 新增 / 丢失覆盖 | 2114 / 0 | 220 / 0 |
| 聚合输出 | 875 → 2989 | 98 → 318 |
| 新增 / 丢失输出 | 2114 / 0 | 220 / 0 |
| 预测变化样本 | 2416 | 253 |
| 类别翻转 | 302 | 33 |
| 投票未变但聚合预测变化 | 302 | 33 |
| LF 冲突 | 1 → 4 | 0 → 0 |
| 概率变化样本 | 2983 | 317 |
| 最大概率差的均值 | 0.093930 | 0.090466 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.80% | 63.20% |
| 全量 Macro-F1 | 30.62% | 81.71% |

验证集：修复 252 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_question_no_promo | 2431 | 258 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8e7c534ac0a9bcd488b4a3b679c3aaf713e6ba16f0eab140c0747bf75fa6c15b | efec5a1e2194e61a437c7a141fccd06e16b9be577eae4b97710a256ceeb62938 |
| results/lf_votes.csv | b4ffb925115b21c65f7ef90d3b52b62e9d49fca359ebd2ea5a508954dfd81b2f | 744ee2d62bd23f6f451c337f87e9650dc866324f59389de7bae326c7f3a1531e |
| Snorkel/weak_labels.csv | d5140e4ccfdd364e76fd2d00bb5bbc188fe9d2fbbc8b76c5c009f3ba2a20f20f | 19aafcc766f0eefbb55d9dbc033d7b4f8cf618cb8f3c18fba948b72e49c5f02a |

</details>
