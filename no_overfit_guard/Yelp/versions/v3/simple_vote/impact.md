# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10162 | 1304 |
| LF 覆盖 | 17912 → 20447 | 2353 → 2636 |
| LF 新增 / 丢失覆盖 | 2923 / 388 | 340 / 57 |
| 聚合输出 | 17422 → 19817 | 2303 → 2556 |
| 新增 / 丢失输出 | 3251 / 856 | 374 / 121 |
| 预测变化样本 | 4280 | 522 |
| 类别翻转 | 173 | 27 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 891 → 1473 | 96 → 180 |
| 概率变化样本 | 4813 | 591 |
| 最大概率差的均值 | 0.074172 | 0.073706 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.26% | 60.50% |
| 全量 Macro-F1 | 63.00% | 71.28% |

验证集：修复 356 · 退化 43 · 新增误标 45


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lex_pos_staff_clean | 1890 | 273 |
| lf_lex_neg_turn_final | 4235 | 492 |
| lf_short_positive_praise | 2424 | 346 |
| lf_pattern_neg_incident | 2427 | 304 |
| lf_lex_neg_regret_compare | 1263 | 146 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1737cfd4fbaac2cddd82a124967ea9f26bce201bb552190a4a297af0e23cba0b | 0e17e4c2fa7733b4a5192022bee8fce3b2e9c674d482af104be004db88e3b9af |
| results/lf_votes.csv | 19d65f0ddec13f4c9a1fd8d6feab09621cbdec57689c486f126a6877ba0e9d02 | 6b1d9bd6415d1c54842e193212ba885f9128394885b43d5ea16d1039ed3a87a2 |
| simple_vote/weak_labels.csv | f1519e7c56d931bef8803c3a6317729f67df9714124511b26f1899cb6fc344d6 | 19fc0a769ee82cd14480b52fd497a413fcbcac0a912bdcf73971720285871597 |

</details>
