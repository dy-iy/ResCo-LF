# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 350 | 103 |
| LF 覆盖 | 785 → 836 | 229 → 240 |
| LF 新增 / 丢失覆盖 | 67 / 16 | 14 / 3 |
| 聚合输出 | 776 → 824 | 227 → 237 |
| 新增 / 丢失输出 | 72 / 24 | 14 / 4 |
| 预测变化样本 | 98 | 19 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 17 | 3 → 3 |
| 概率变化样本 | 101 | 20 |
| 最大概率差的均值 | 0.039769 | 0.033550 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 71.10% | 75.97% |
| 全量 Macro-F1 | 82.39% | 86.26% |

验证集：修复 15 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_peer_dialogue_no_promo_structural | 47 | 14 |
| lf_referral_instruction_structural | 216 | 66 |
| lf_casual_banter_lexicon | 98 | 29 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8b0263134d8d2843366addfe16c1908e92f10237b0a29a43cd16d3dd5335b960 | fe707ee1ab42c51484bee6d68a6fc3e43ae8c5c7469050546665fa99e6cbd21d |
| results/lf_votes.csv | b215f016bcb07896f26d102478acb8dd94a6da36d4eab074729b591164261731 | 178013ede6ce703c0439b0b825c2a069a4bdf528b69a622a02a5e7d0d0668d13 |
| simple_vote/weak_labels.csv | b7f6f622ef2899cd844c6d2c14faae48f149a84c2575590f75b512b4b921ac39 | c3b3a4312f0be46e251e0096ed2915e66fbadf77ee3653313f2374027ed8fdfa |

</details>
