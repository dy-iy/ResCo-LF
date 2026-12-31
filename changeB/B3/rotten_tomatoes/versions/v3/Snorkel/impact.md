# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1672 | 201 |
| LF 覆盖 | 2552 → 3017 | 292 → 358 |
| LF 新增 / 丢失覆盖 | 465 / 0 | 66 / 0 |
| 聚合输出 | 2552 → 3017 | 292 → 358 |
| 新增 / 丢失输出 | 465 / 0 | 66 / 0 |
| 预测变化样本 | 506 | 67 |
| 类别翻转 | 41 | 1 |
| 投票未变但聚合预测变化 | 19 | 1 |
| LF 冲突 | 37 → 65 | 6 → 6 |
| 概率变化样本 | 2837 | 338 |
| 最大概率差的均值 | 0.047558 | 0.049029 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.69% | 26.67% |
| 全量 Macro-F1 | 32.82% | 38.70% |

验证集：修复 54 · 退化 1 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_craft_praise_lexicon | 1049 | 123 |
| lf_neg_short_dismissal | 241 | 29 |
| lf_neg_quality_lexicon | 462 | 59 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 43c79b61687779b270a337f61394b5cf7f881caef4d78d44a18d4795de49a1c9 | 6ef2a88cef8ef2950606a243b9f93b0f667c969254873ab510ceb118a2ebc8dd |
| results/lf_votes.csv | d55bdc8ec4af7d202f616b43195be6c4ae3820bde52fb7495a2ced62b0530ce3 | ff709c9aa5cc0ace46d2567bd8840df5590bd016eb34e2db252a7c07f7532b3f |
| Snorkel/weak_labels.csv | 7e7614121b5ad628dcd7be8be472ed953bdb3245ffcfb0a681860be2991ed287 | 00ed06014468da5dde55c29ef3cffdab7596fe68c006514378df1d378dbcbd33 |

</details>
