# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7903 | 1039 |
| LF 覆盖 | 16378 → 17744 | 2098 → 2281 |
| LF 新增 / 丢失覆盖 | 1438 / 72 | 193 / 10 |
| 聚合输出 | 16378 → 17744 | 2098 → 2281 |
| 新增 / 丢失输出 | 1438 / 72 | 193 / 10 |
| 预测变化样本 | 2012 | 270 |
| 类别翻转 | 502 | 67 |
| 投票未变但聚合预测变化 | 20 | 1 |
| LF 冲突 | 709 → 1082 | 89 → 135 |
| 概率变化样本 | 11544 | 1402 |
| 最大概率差的均值 | 0.043195 | 0.046371 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.68% | 52.68% |
| 全量 Macro-F1 | 62.78% | 64.08% |

验证集：修复 166 · 退化 52 · 新增误标 94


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
| Snorkel/metrics.json | dedf7026ad9ea58769e8c5009ab14332699d125e7c30cc328fc6d1a3ec06e607 | 8460b0e39b81d5076c7a11f2211ee7f6aad0f797b0754f9baf9895e114dd33c0 |
| results/lf_votes.csv | 9aa7207a437ba7180b759424185c114635dd37b1f3a612a25c2cb56684d0e3b8 | c086d9489fec4d1d00b56173064f4858f1f99cf5a9fab298e531451085103f1c |
| Snorkel/weak_labels.csv | 213074a2ac1b63e27bbed4a560e3be200e014ec09aa1d6b057a1ff182e5aa404 | 13bc45413987b03bfcdb4b4aa9e76fac38dadf007bdb65a3ea559542e5c1325d |

</details>
