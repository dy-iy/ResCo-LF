# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 350 | 103 |
| LF 覆盖 | 785 → 836 | 229 → 240 |
| LF 新增 / 丢失覆盖 | 67 / 16 | 14 / 3 |
| 聚合输出 | 785 → 836 | 229 → 240 |
| 新增 / 丢失输出 | 67 / 16 | 14 / 3 |
| 预测变化样本 | 93 | 19 |
| 类别翻转 | 10 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 17 | 3 → 3 |
| 概率变化样本 | 604 | 165 |
| 最大概率差的均值 | 0.042590 | 0.035892 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 71.75% | 76.95% |
| 全量 Macro-F1 | 82.86% | 86.92% |

验证集：修复 16 · 退化 0 · 新增误标 0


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
| Snorkel/metrics.json | b03f81284e9d98479e7835fa6cf31fcb1836b60c97a0f56d465668d905e84ec0 | 241cfbeeb09d01a898d660dc1ea4ed34c2ce929f68e39d630851b6a453052e64 |
| results/lf_votes.csv | b215f016bcb07896f26d102478acb8dd94a6da36d4eab074729b591164261731 | 178013ede6ce703c0439b0b825c2a069a4bdf528b69a622a02a5e7d0d0668d13 |
| Snorkel/weak_labels.csv | 08e0c0bd7cd1d0f50ca4ea98da4d7b8009d3a8f275400471555dbdae8b8cfd66 | 602d44bac2b2528767542d29347fd77793560c02a8e0435463f250dd854a565d |

</details>
