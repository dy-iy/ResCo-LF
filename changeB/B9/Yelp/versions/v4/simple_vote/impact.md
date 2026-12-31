# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7903 | 1039 |
| LF 覆盖 | 16378 → 17744 | 2098 → 2281 |
| LF 新增 / 丢失覆盖 | 1438 / 72 | 193 / 10 |
| 聚合输出 | 15986 → 17205 | 2046 → 2216 |
| 新增 / 丢失输出 | 1583 / 364 | 216 / 46 |
| 预测变化样本 | 1961 | 263 |
| 类别翻转 | 14 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 709 → 1082 | 89 → 135 |
| 概率变化样本 | 2282 | 303 |
| 最大概率差的均值 | 0.033051 | 0.035401 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.53% | 53.08% |
| 全量 Macro-F1 | 63.29% | 65.60% |

验证集：修复 165 · 退化 30 · 新增误标 52


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 631 | 86 |
| lf_pos_positive_narrative | 187 | 26 |
| lf_pos_final_affirm_lexicon | 5546 | 741 |
| lf_neg_staff_attitude_balance | 1120 | 128 |
| lf_pos_loyal_repeat_pattern | 891 | 102 |
| lf_neg_billing_policy_pattern | 144 | 20 |
| lf_neg_final_verdict_shift | 372 | 43 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2ac26a0c67cc5b4815c0b6ea7fc86d7d1257dcc5f93e7e503e4fa0bb92a712c7 | f2b3aaf1fd4d323724725b18807a6c659b6bc0d0b27a6d737850b273c40b8e8c |
| results/lf_votes.csv | 9aa7207a437ba7180b759424185c114635dd37b1f3a612a25c2cb56684d0e3b8 | c086d9489fec4d1d00b56173064f4858f1f99cf5a9fab298e531451085103f1c |
| simple_vote/weak_labels.csv | 4144e8401076262f21bf0136b252114e0fd78a32dcbd8338aac316ef7f14e916 | 2dbe6559fd65c7274ae78d7b66bd1bce0a675f853cf1281e25a3cc65f09c67c6 |

</details>
