# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1115 | 150 |
| LF 覆盖 | 2513 → 2875 | 316 → 370 |
| LF 新增 / 丢失覆盖 | 382 / 20 | 59 / 5 |
| 聚合输出 | 2513 → 2875 | 316 → 370 |
| 新增 / 丢失输出 | 382 / 20 | 59 / 5 |
| 预测变化样本 | 475 | 68 |
| 类别翻转 | 73 | 4 |
| 投票未变但聚合预测变化 | 22 | 2 |
| LF 冲突 | 68 → 108 | 8 → 13 |
| 概率变化样本 | 2891 | 374 |
| 最大概率差的均值 | 0.057727 | 0.060582 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.04% | 27.89% |
| 全量 Macro-F1 | 36.94% | 41.00% |

验证集：修复 46 · 退化 5 · 新增误标 17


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
| Snorkel/metrics.json | 868c184674bb05bffefbab1f9fb44ddc700f1fa1be0ca82f9a2f7b3951e6f67e | 4ad758572455dfc3a467f82368d2ba66d1a85e73093ae7732eb0b0b5c9abb1b4 |
| results/lf_votes.csv | 2064ea68ac23c0281e019992b8c92e0bedcf7acb2a6a27b1f881a61160a2a1f0 | aae576bd151af5147c9c3e7c2d98e8491eaa856caef27ae9d3e75d95abce6948 |
| Snorkel/weak_labels.csv | d140a8f3d835ae570cda839eca1068bd3ef54514bb1e78aac533b4ff4bf405a5 | 046457f897357192dc4df2c9f7980ea7acfca3eb4c37bcacd00dc8a7048479f9 |

</details>
