# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4251 | 543 |
| LF 覆盖 | 21917 → 22448 | 2794 → 2865 |
| LF 新增 / 丢失覆盖 | 607 / 76 | 81 / 10 |
| 聚合输出 | 20999 → 21533 | 2695 → 2761 |
| 新增 / 丢失输出 | 876 / 342 | 115 / 49 |
| 预测变化样本 | 1235 | 169 |
| 类别翻转 | 17 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2372 → 2603 | 280 → 314 |
| 概率变化样本 | 1839 | 245 |
| 最大概率差的均值 | 0.020342 | 0.021443 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 64.21% | 66.50% |
| 全量 Macro-F1 | 74.46% | 76.63% |

验证集：修复 103 · 退化 16 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_tail_glow | 217 | 24 |
| lf_neg_final_verdict_lex | 124 | 14 |
| lf_neg_comparison_diminish_lex | 2161 | 288 |
| lf_neg_coupon_friction_lex | 1703 | 227 |
| lf_pos_unqualified_praise_pattern | 389 | 49 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d2ff1a8c6a2c7f775e72bfd541cbaf61b3e716fc3191d747065eb4d671496d59 | d94fe4b23618ead40b2ea873cfe6df2b12959bd035876829398830d6b7f75a0d |
| results/lf_votes.csv | 2928cb43d2904e9c11f1253a85deb00e86ae51071cf3159907045503954bf927 | 648d6ecbb0ea67f71c032f7104b0e57ecc35775b85ecdf65a3605885e39cd12c |
| simple_vote/weak_labels.csv | c82d287079bb983e93e53c4705d63ca89b2815b7abae7fc709ee6edee9079752 | ab1acdb16986985387809b1b624db0ae928ac16211ee4f96f1d5432c714090e5 |

</details>
