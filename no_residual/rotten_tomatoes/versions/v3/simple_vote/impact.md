# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1115 | 150 |
| LF 覆盖 | 2513 → 2875 | 316 → 370 |
| LF 新增 / 丢失覆盖 | 382 / 20 | 59 / 5 |
| 聚合输出 | 2459 → 2810 | 308 → 360 |
| 新增 / 丢失输出 | 397 / 46 | 58 / 6 |
| 预测变化样本 | 444 | 64 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 68 → 108 | 8 → 13 |
| 概率变化样本 | 463 | 64 |
| 最大概率差的均值 | 0.025837 | 0.029108 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 23.76% | 27.89% |
| 全量 Macro-F1 | 36.70% | 41.33% |

验证集：修复 46 · 退化 2 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 46 | 9 |
| lf_new_pos_praise_tail | 819 | 102 |
| lf_new_pos_craft_praise | 178 | 29 |
| lf_new_neg_faint_contrast | 56 | 14 |
| lf_new_neg_craft_fail | 104 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 80a77ca018cb4b4e70bca59fac1f8f46599012328cf5f9d372a7a70af3996c09 | 3de1bb1231e917ed1707870d3434ccff61e4ee959a87a0d23e8cd31a38d0c8e8 |
| results/lf_votes.csv | 2064ea68ac23c0281e019992b8c92e0bedcf7acb2a6a27b1f881a61160a2a1f0 | aae576bd151af5147c9c3e7c2d98e8491eaa856caef27ae9d3e75d95abce6948 |
| simple_vote/weak_labels.csv | 886a47dfa6f81a185613e1648e8839f867f02351f4315e70ffeb453abbcc5e3c | 6df5e2937a94a86fad2d3d87ad3d78efa7aac9572191966f00efa2af4d9844bc |

</details>
