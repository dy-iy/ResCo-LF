# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7559 | 969 |
| LF 覆盖 | 14267 → 15292 | 1763 → 1894 |
| LF 新增 / 丢失覆盖 | 1025 / 0 | 131 / 0 |
| 聚合输出 | 13901 → 14875 | 1732 → 1847 |
| 新增 / 丢失输出 | 1154 / 180 | 137 / 22 |
| 预测变化样本 | 1339 | 159 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 771 → 1073 | 92 → 130 |
| 概率变化样本 | 1659 | 201 |
| 最大概率差的均值 | 0.033272 | 0.032815 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.80% | 64.24% |
| 全量 Macro-F1 | 71.55% | 73.60% |

验证集：修复 100 · 退化 14 · 新增误标 37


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
| simple_vote/metrics.json | 20310bb9535f252b2a0ce6c256bcefa999738ee1a36249c018bfb6618f241c08 | 36bcedec739b234880ed147e16b347200908ddd98adff60b2f4a71fd0cdf200c |
| results/lf_votes.csv | b79a04a0a37ca7666973c14a14c0d4f3b358c5dca3877f67587c4e903e61b5ad | 6bc20d2dc8ee5b8a3e94c82da55138ad38fb938f4efb874d1581b8dadc294416 |
| simple_vote/weak_labels.csv | da038c1422f69c15e2bda7438b2d6fca8705b14df66a3ca751afdf589b11cea6 | b23ab0811c73a3370f9f97d33ce7eb4e326d409f237ad4543aac8ec6f27aae72 |

</details>
