# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 209 | 93 |
| LF 覆盖 | 588 → 620 | 206 → 221 |
| LF 新增 / 丢失覆盖 | 32 / 0 | 15 / 0 |
| 聚合输出 | 585 → 614 | 206 → 220 |
| 新增 / 丢失输出 | 32 / 3 | 15 / 1 |
| 预测变化样本 | 35 | 16 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 16 | 2 → 9 |
| 概率变化样本 | 45 | 22 |
| 最大概率差的均值 | 0.015544 | 0.030141 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.91% | 70.45% |
| 全量 Macro-F1 | 79.45% | 82.71% |

验证集：修复 14 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_structural_fan_thread_no_promo | 74 | 31 |
| lf_lexicon_value_debate | 15 | 10 |
| lf_lexicon_mentorship_testimony_chain | 126 | 51 |
| lf_lexicon_banter_no_pitch | 23 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | de4d4a1f9ce804292b202423ce50cd14508541dc856784aca7cd1d1519bb77c2 | 1405fe8fdee2fece5897c6c2ba03cb6075f83565a47b34262f24a2ec25b0caef |
| results/lf_votes.csv | 042ea4a382eaf8d3d65e5f4365a90190042cf2d24963d3dc4f245a13ed60173e | b1e5c823eccc750fc2d59ca087347655a0f463adcd027e101a94569d08333f05 |
| simple_vote/weak_labels.csv | 1df002c7faea2702649a692485da03862160ed634b092132b167556d3e3eeb4e | 766929b7ef5fcabe27a44ce54b6379382e3040caf81e5907cbb1495364c8632d |

</details>
