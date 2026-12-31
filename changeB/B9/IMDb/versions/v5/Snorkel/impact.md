# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7559 | 969 |
| LF 覆盖 | 14267 → 15292 | 1763 → 1894 |
| LF 新增 / 丢失覆盖 | 1025 / 0 | 131 / 0 |
| 聚合输出 | 14267 → 15292 | 1763 → 1894 |
| 新增 / 丢失输出 | 1025 / 0 | 131 / 0 |
| 预测变化样本 | 1240 | 162 |
| 类别翻转 | 215 | 31 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 771 → 1073 | 92 → 130 |
| 概率变化样本 | 10369 | 1251 |
| 最大概率差的均值 | 0.047222 | 0.049792 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.32% | 64.88% |
| 全量 Macro-F1 | 71.76% | 73.69% |

验证集：修复 108 · 退化 19 · 新增误标 54


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_mediocrity_balance | 1675 | 233 |
| lf_pos_mixed_caveat_balance | 5010 | 630 |
| lf_neg_avoid_recommendation | 772 | 98 |
| lf_neg_so_bad_funny | 458 | 69 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c958d228be751f85fdfb5cb823447cdd1410f5c956c3d931696cdca3760b25f4 | 89e9418db90a3a0c2f41900a646b93ddb6ab6fd167f5b1ed92cd3c12ccc2f2b4 |
| results/lf_votes.csv | b79a04a0a37ca7666973c14a14c0d4f3b358c5dca3877f67587c4e903e61b5ad | 6bc20d2dc8ee5b8a3e94c82da55138ad38fb938f4efb874d1581b8dadc294416 |
| Snorkel/weak_labels.csv | 1e9a1972887e5c08f263a8105881296ad5f6f4e2272037080044d313ce55aff9 | fcbccec7fbbfd03b8743f6677353180a7229eabcd1c3bb88de2bc9421566f371 |

</details>
