# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 9459 | 1195 |
| LF 覆盖 | 14177 → 14488 | 1787 → 1804 |
| LF 新增 / 丢失覆盖 | 995 / 684 | 122 / 105 |
| 聚合输出 | 13587 → 13953 | 1714 → 1740 |
| 新增 / 丢失输出 | 1277 / 911 | 161 / 135 |
| 预测变化样本 | 2232 | 303 |
| 类别翻转 | 44 | 7 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1449 → 1504 | 174 → 184 |
| 概率变化样本 | 2762 | 368 |
| 最大概率差的均值 | 0.056776 | 0.061271 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.00% | 61.28% |
| 全量 Macro-F1 | 68.10% | 71.91% |

验证集：修复 144 · 退化 62 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_tail_resolution | 2362 | 304 |
| lf_neg_confusion_pointless_lex | 2257 | 323 |
| lf_pos_classic_appreciation_lex | 4775 | 557 |
| lf_neg_mixed_contrast_verdict_lex | 1340 | 180 |
| lf_pos_engagement_acclaim_lex | 809 | 109 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9609d14d49aec3f220661c4eff690a946cb23dd004685c8c918bf7b5af98b6e3 | fbef7317f67c8d2bace259610e8aa712b68112686e5627d6341d64af6b5d1783 |
| results/lf_votes.csv | bd7e7910c38b1c6d8b102f93030573ff3432097632a59e072af1b3cddda59b56 | f58376927fd9daa140638e23f646f5704a071fdf880f3f296693de05d9b665bb |
| simple_vote/weak_labels.csv | 1dc930416b3e4854357da6d6c9d276ec577e34b93749d83913aa17e923193a04 | c3ad15a483f9df98ed3852a0b2b4ffbb2f5a2fd09e9428ac2bfc0f51ca6dd4a3 |

</details>
