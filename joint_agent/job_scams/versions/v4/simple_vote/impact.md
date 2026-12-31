# v2 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 286 | 46 |
| LF 覆盖 | 7438 → 7481 | 941 → 943 |
| LF 新增 / 丢失覆盖 | 48 / 5 | 4 / 2 |
| 聚合输出 | 7322 → 7441 | 919 → 940 |
| 新增 / 丢失输出 | 137 / 18 | 24 / 3 |
| 预测变化样本 | 160 | 28 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 116 → 136 | 23 → 25 |
| 概率变化样本 | 163 | 28 |
| 最大概率差的均值 | 0.004639 | 0.005267 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.57% | 64.33% |
| 全量 Macro-F1 | 63.27% | 67.73% |

验证集：修复 25 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spare_time_income | 24 | 8 |
| lf_scam_application_redirect_link | 49 | 5 |
| lf_nonscam_local_role_template | 213 | 33 |
| lf_scam_apply_instruction_anomaly | 18 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 469bcdedd5890d83995a78b3ef075dee22267577bd3f1831c2f23d750c7c8809 | 7b82d8ea9e15143a7a782a93c7211846ea241757a6b0de1277f5e50f15b9690b |
| results/lf_votes.csv | 9be3e92436c31b593f0d9b231234bfa5fbf18a7d0af620570135c3cbecc41ef7 | 896dec841d97bda6b7492ab2cd4cf5659ce501e6ee5bd9c2c03e29bda1f696b6 |
| simple_vote/weak_labels.csv | 306054ab92b60bf7098dd4d26073ca4ae610e8f7b09d748e01c6f75410403a21 | 8a4c43ccf2c4a55432867efffaf554ef629a448f87fc2044a7dcd75c93822b38 |

</details>
