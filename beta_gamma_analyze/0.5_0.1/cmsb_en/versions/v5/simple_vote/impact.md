# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 95 | 18 |
| LF 覆盖 | 868 → 903 | 117 → 123 |
| LF 新增 / 丢失覆盖 | 35 / 0 | 6 / 0 |
| 聚合输出 | 858 → 896 | 117 → 123 |
| 新增 / 丢失输出 | 39 / 1 | 6 / 0 |
| 预测变化样本 | 40 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 11 → 12 | 0 → 0 |
| 概率变化样本 | 40 | 6 |
| 最大概率差的均值 | 0.010240 | 0.011538 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.08% | 45.00% |
| 全量 Macro-F1 | 56.75% | 58.47% |

验证集：修复 5 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_height_question | 12 | 5 |
| lf_new_sexist_disclaimer_gender | 83 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e5c073ac0c0b1df2f55d081aa1bf333e829125e73660cf0ca2c4393a1240cdab | a794686e2637559b763a219475929004e87aa19c6db66fd4560d7e1c383d8344 |
| results/lf_votes.csv | c84dbb13697467421a6335ac0d20bd177e5e75c7e6ed9b16a8b849a82cff0fef | 232ccffb01538d5990188e992fdbe53973775edeace03ee460563f9a43871ba2 |
| simple_vote/weak_labels.csv | 233e506a58e17e87c2eda8ee654be2e4789b0fb423d31bc5abd70894de8332d8 | ba6909ec495e30aef1a83646dc7fe8fb37d34a8467531c01c9af94ce7b5e2e1b |

</details>
