# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 9594 | 1268 |
| LF 覆盖 | 17744 → 19420 | 2281 → 2506 |
| LF 新增 / 丢失覆盖 | 1740 / 64 | 230 / 5 |
| 聚合输出 | 17205 → 18867 | 2216 → 2446 |
| 新增 / 丢失输出 | 1884 / 222 | 248 / 18 |
| 预测变化样本 | 2113 | 266 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1082 → 1219 | 135 → 144 |
| 概率变化样本 | 2378 | 299 |
| 最大概率差的均值 | 0.034510 | 0.034947 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.08% | 58.26% |
| 全量 Macro-F1 | 65.60% | 69.25% |

验证集：修复 206 · 退化 9 · 新增误标 42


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
| simple_vote/metrics.json | f2b3aaf1fd4d323724725b18807a6c659b6bc0d0b27a6d737850b273c40b8e8c | 9cac46b6bd7b9749e63bf4521c9074381cc06a90fa8d81ac4d450633dd13e764 |
| results/lf_votes.csv | c086d9489fec4d1d00b56173064f4858f1f99cf5a9fab298e531451085103f1c | a84b4706167fa5987653ecc7e3bcd4038d44eefdcac9986e4eeb18173e40d7e2 |
| simple_vote/weak_labels.csv | 2dbe6559fd65c7274ae78d7b66bd1bce0a675f853cf1281e25a3cc65f09c67c6 | 5e2cbeaceb8ad923f49c64df81df18f6ed27a8b2d138959c309d81d832e1a341 |

</details>
