# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 14356 | 1862 |
| LF 覆盖 | 20602 → 23317 | 2696 → 3033 |
| LF 新增 / 丢失覆盖 | 2726 / 11 | 338 / 1 |
| 聚合输出 | 20602 → 23317 | 2696 → 3033 |
| 新增 / 丢失输出 | 2726 / 11 | 338 / 1 |
| 预测变化样本 | 3246 | 401 |
| 类别翻转 | 509 | 62 |
| 投票未变但聚合预测变化 | 56 | 7 |
| LF 冲突 | 1338 → 2716 | 180 → 338 |
| 概率变化样本 | 15482 | 1970 |
| 最大概率差的均值 | 0.060104 | 0.060450 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.24% | 69.21% |
| 全量 Macro-F1 | 73.61% | 76.20% |

验证集：修复 258 · 退化 31 · 新增误标 142


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_food_quality_balance | 269 | 31 |
| lf_pos_contrast_praise_tail_balance | 11707 | 1550 |
| lf_neg_dissatisfied_verdict_balance | 1503 | 196 |
| lf_neg_owner_attitude_tail_lex | 1207 | 145 |
| lf_neg_deterioration_pattern | 526 | 51 |
| lf_pos_defend_praise_pattern | 584 | 106 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fa6790b540e5bdf5a60ce1595d3f4c68405acd03506333f4631765848923db45 | a7f7beb809eb2801a3fe2153943c8cdf41daea52960f4f6bcb40aa313e123356 |
| results/lf_votes.csv | 57978f5fba07af2bfc90f173b73b92d0d3812350f03dee3d6ed79cd346d1fef1 | 60f9c4d588720eddad3299ef4a4e7bbc3365d171fdb82452adaf72ed75345941 |
| Snorkel/weak_labels.csv | 65128baeaf767903801248b3b3b667b7b9091f7d277904f1d1b67a187d80e699 | 6f5da285fd6c919236192ae4f4c82f2b0df6e0515892cd310e0c6edaf0bdd535 |

</details>
