# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 121 | 16 |
| LF 覆盖 | 862 → 868 | 115 → 117 |
| LF 新增 / 丢失覆盖 | 51 / 45 | 8 / 6 |
| 聚合输出 | 849 → 858 | 115 → 117 |
| 新增 / 丢失输出 | 54 / 45 | 8 / 6 |
| 预测变化样本 | 99 | 14 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 11 | 0 → 0 |
| 概率变化样本 | 99 | 14 |
| 最大概率差的均值 | 0.027153 | 0.026923 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.38% | 43.08% |
| 全量 Macro-F1 | 53.45% | 56.75% |

验证集：修复 8 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_no_gender_terms | 56 | 7 |
| lf_new_nonsexist_idiom_simile | 53 | 5 |
| lf_new_nonsexist_condemn_sexism | 3 | 2 |
| lf_new_sexist_profession_dismissal | 4 | 1 |
| lf_new_sexist_gender_preference_claim | 5 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e5fdc3d097b8cdb71cfafb546f626428a614560bf7c2506b966c0a4e3aff7bae | e5c073ac0c0b1df2f55d081aa1bf333e829125e73660cf0ca2c4393a1240cdab |
| results/lf_votes.csv | 259e823e94722d6a58790c598f0b8a02bc49d681373fac75ca48697ea7d46884 | c84dbb13697467421a6335ac0d20bd177e5e75c7e6ed9b16a8b849a82cff0fef |
| simple_vote/weak_labels.csv | 3ae2fc1a22a20c48c61fea106155c5a4badb7f1cf6e4e78c0e302befbeb11a2b | 233e506a58e17e87c2eda8ee654be2e4789b0fb423d31bc5abd70894de8332d8 |

</details>
