# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 9459 | 1195 |
| LF 覆盖 | 14177 → 14488 | 1787 → 1804 |
| LF 新增 / 丢失覆盖 | 995 / 684 | 122 / 105 |
| 聚合输出 | 14177 → 14488 | 1787 → 1804 |
| 新增 / 丢失输出 | 995 / 684 | 122 / 105 |
| 预测变化样本 | 2049 | 265 |
| 类别翻转 | 370 | 38 |
| 投票未变但聚合预测变化 | 104 | 6 |
| LF 冲突 | 1449 → 1504 | 174 → 184 |
| 概率变化样本 | 9275 | 1166 |
| 最大概率差的均值 | 0.063894 | 0.065923 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 61.96% |
| 全量 Macro-F1 | 69.44% | 71.64% |

验证集：修复 120 · 退化 71 · 新增误标 40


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
| Snorkel/metrics.json | 24d4c3f12f42c54bb869ccecdeb944f4d90e4de707449e78c1a0ee066f732d5e | 43e54398907be8c75123050370c74197f5c035b3ce68799bac7d445300ddb63c |
| results/lf_votes.csv | bd7e7910c38b1c6d8b102f93030573ff3432097632a59e072af1b3cddda59b56 | f58376927fd9daa140638e23f646f5704a071fdf880f3f296693de05d9b665bb |
| Snorkel/weak_labels.csv | 19bd5f590ef2e3bcba5dcc4ba6afbb044659c81ecebe5977430b929f2ebac71a | 400a602666191c787395d1794612fc5310e54455c24d2cd21a517ca779602ec5 |

</details>
