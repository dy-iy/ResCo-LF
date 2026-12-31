# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1026 | 135 |
| LF 覆盖 | 2539 → 3006 | 292 → 363 |
| LF 新增 / 丢失覆盖 | 467 / 0 | 71 / 0 |
| 聚合输出 | 2510 → 2944 | 288 → 352 |
| 新增 / 丢失输出 | 468 / 34 | 70 / 6 |
| 预测变化样本 | 506 | 77 |
| 类别翻转 | 4 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 36 → 91 | 5 → 14 |
| 概率变化样本 | 518 | 78 |
| 最大概率差的均值 | 0.029826 | 0.036620 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 27.04% |
| 全量 Macro-F1 | 32.96% | 40.04% |

验证集：修复 60 · 退化 3 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_too_much_fail | 293 | 34 |
| lf_neg_post_contrast_lexicon | 233 | 26 |
| lf_pos_craft_style_lexicon | 337 | 46 |
| lf_neg_script_craft_critique | 155 | 17 |
| lf_pos_recommend_endorse | 161 | 23 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | bdf5760903f19b0d10e6d2e003ebf3500b0db07b41f0133409ebaeee58371631 | 4b44d99fd6a7d40bb0e28176b1e1e824aaa6e1f6dc88b4e37dfbdb409527bfa2 |
| results/lf_votes.csv | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c | 537268da97529004a173f58d6abc02c57b582aace04161c5b84ba41aa16eeb61 |
| simple_vote/weak_labels.csv | 6bd4256b0b8458123d2447082d846b96f6aa39596893f9f229925df38fcb99e6 | 421cf9c431ae63ec2dcb485905027766700fd57c339ecab212b5ad9df57678df |

</details>
