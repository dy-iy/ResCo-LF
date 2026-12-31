# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 12253 | 1560 |
| LF 覆盖 | 19284 → 21467 | 2477 → 2766 |
| LF 新增 / 丢失覆盖 | 2405 / 222 | 312 / 23 |
| 聚合输出 | 19284 → 21467 | 2477 → 2766 |
| 新增 / 丢失输出 | 2405 / 222 | 312 / 23 |
| 预测变化样本 | 3418 | 421 |
| 类别翻转 | 791 | 86 |
| 投票未变但聚合预测变化 | 277 | 25 |
| LF 冲突 | 1736 → 1933 | 207 → 226 |
| 概率变化样本 | 15198 | 1944 |
| 最大概率差的均值 | 0.071592 | 0.071093 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.58% | 63.63% |
| 全量 Macro-F1 | 68.70% | 72.70% |

验证集：修复 271 · 退化 41 · 新增误标 127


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
| Snorkel/metrics.json | 226311cc8a2b06dcb741174a72f7d28767660511ecfd99524e30a55e548c451c | 4758917035734c281469b191ca67da0bc4d30e96a8798e51aee0453d46517b89 |
| results/lf_votes.csv | 73fc7173cef60a043a1604a88c33cfdfe9e06b9f9cc169042f46cd4666ed5994 | 9f8e125a13757286990f6a85d1e567de515a51476aa54ff3f7957f9f1cc5af10 |
| Snorkel/weak_labels.csv | bbb0cc45a596fdf7fac80da0393746f6ec3cbfc209d37b62475dd5be729bef58 | 4e971ec0005b42af5b85955a0a8dd9bb4f13324bd04f2e1af2f0658b69096490 |

</details>
