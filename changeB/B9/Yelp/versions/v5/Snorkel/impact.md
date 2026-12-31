# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 9594 | 1268 |
| LF 覆盖 | 17744 → 19420 | 2281 → 2506 |
| LF 新增 / 丢失覆盖 | 1740 / 64 | 230 / 5 |
| 聚合输出 | 17744 → 19420 | 2281 → 2506 |
| 新增 / 丢失输出 | 1740 / 64 | 230 / 5 |
| 预测变化样本 | 2194 | 279 |
| 类别翻转 | 390 | 44 |
| 投票未变但聚合预测变化 | 81 | 8 |
| LF 冲突 | 1082 → 1219 | 135 → 144 |
| 概率变化样本 | 12152 | 1517 |
| 最大概率差的均值 | 0.056573 | 0.055906 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.68% | 58.29% |
| 全量 Macro-F1 | 64.08% | 68.43% |

验证集：修复 226 · 退化 13 · 新增误标 48


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_final_affirm_lexicon | 386 | 43 |
| lf_pos_overall_endorse_balance | 6788 | 916 |
| lf_neg_long_narrative_balance | 2327 | 288 |
| lf_neg_service_wait_friction | 479 | 77 |
| lf_neg_cancel_appointment_pattern | 44 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8460b0e39b81d5076c7a11f2211ee7f6aad0f797b0754f9baf9895e114dd33c0 | 5ae55537ec1d3f324fdfb8bb43ccce4d6bfb945bfd3efa890d7d0626208df062 |
| results/lf_votes.csv | c086d9489fec4d1d00b56173064f4858f1f99cf5a9fab298e531451085103f1c | a84b4706167fa5987653ecc7e3bcd4038d44eefdcac9986e4eeb18173e40d7e2 |
| Snorkel/weak_labels.csv | 13bc45413987b03bfcdb4b4aa9e76fac38dadf007bdb65a3ea559542e5c1325d | 40c95001787074211414efe8d7b5d2aa1fec1502ce8678a7a8c2e3680c29b9fc |

</details>
