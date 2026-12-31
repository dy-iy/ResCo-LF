# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 12253 | 1560 |
| LF 覆盖 | 19284 → 21467 | 2477 → 2766 |
| LF 新增 / 丢失覆盖 | 2405 / 222 | 312 / 23 |
| 聚合输出 | 18517 → 20668 | 2390 → 2679 |
| 新增 / 丢失输出 | 2704 / 553 | 356 / 67 |
| 预测变化样本 | 3274 | 426 |
| 类别翻转 | 17 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1736 → 1933 | 207 → 226 |
| 概率变化样本 | 3816 | 512 |
| 最大概率差的均值 | 0.053476 | 0.056848 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.79% | 62.32% |
| 全量 Macro-F1 | 68.79% | 71.91% |

验证集：修复 244 · 退化 34 · 新增误标 115


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 1180 | 163 |
| lf_pos_mitigated_praise | 7833 | 998 |
| lf_neg_never_again_pattern | 1329 | 183 |
| lf_neg_final_lexicon_deep | 2826 | 340 |
| lf_neg_friction_sequence | 263 | 34 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6dd7433805634c5bfa90f3e75b0287c0fde254cfdcb3d8d1abf7a26ff953170f | 64d1d9e7621edbe9f0cab36012076d31cd072a3bc773ef2aacccf5334151395e |
| results/lf_votes.csv | 73fc7173cef60a043a1604a88c33cfdfe9e06b9f9cc169042f46cd4666ed5994 | 9f8e125a13757286990f6a85d1e567de515a51476aa54ff3f7957f9f1cc5af10 |
| simple_vote/weak_labels.csv | 101a1d6ae7f4b338ce72fb3774008bad29aae075f4660bdb69db19dea953e90d | 69607aab12e234b1d226b2ee0d7cf2131b676d2e8e65de4ddd40f760db5f0891 |

</details>
