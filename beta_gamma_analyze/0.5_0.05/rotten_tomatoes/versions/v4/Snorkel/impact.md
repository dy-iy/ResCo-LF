# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 752 | 111 |
| LF 覆盖 | 3028 → 3104 | 367 → 381 |
| LF 新增 / 丢失覆盖 | 197 / 121 | 34 / 20 |
| 聚合输出 | 3028 → 3104 | 367 → 381 |
| 新增 / 丢失输出 | 197 / 121 | 34 / 20 |
| 预测变化样本 | 379 | 58 |
| 类别翻转 | 61 | 4 |
| 投票未变但聚合预测变化 | 31 | 2 |
| LF 冲突 | 102 → 110 | 12 → 13 |
| 概率变化样本 | 2807 | 353 |
| 最大概率差的均值 | 0.031989 | 0.036605 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.98% | 29.95% |
| 全量 Macro-F1 | 40.42% | 43.27% |

验证集：修复 30 · 退化 9 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_critical_pan | 37 | 8 |
| lf_pos_lexicon_balance | 314 | 56 |
| lf_neg_uninspired_lexicon | 249 | 28 |
| lf_pos_comparative_praise | 105 | 18 |
| lf_neg_craft_critique | 87 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2bf9f5341a009a22875a0481fcd2d2d04d8d22ab874ba82d7ddc20cb70f3141c | b1ac92dd71b895150400af162aaf863a341b0fed003cc6041b868841514faa99 |
| results/lf_votes.csv | 35ff9ea0fdfdd69b5a3507c643e4288c39f0825329e8b09b3a4c4a6418dd3b12 | 32a18336a8d7b2773d0374b60c0c87f2e734e3af7a3dff1e35ce2e71597c80b6 |
| Snorkel/weak_labels.csv | 656f736c390291c26bbb53c5b3bbcfe9a00059db94151515349142a3480efd25 | 1f24580b14346753fb26198593a3d942399bc4934f12c96b7f74ffb89fd202c6 |

</details>
