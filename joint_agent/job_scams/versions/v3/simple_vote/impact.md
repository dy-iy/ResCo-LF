# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 161 | 29 |
| LF 覆盖 | 7438 → 7448 | 941 → 939 |
| LF 新增 / 丢失覆盖 | 13 / 3 | 0 / 2 |
| 聚合输出 | 7322 → 7420 | 919 → 936 |
| 新增 / 丢失输出 | 102 / 4 | 19 / 2 |
| 预测变化样本 | 106 | 21 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 116 → 116 | 23 → 23 |
| 概率变化样本 | 106 | 21 |
| 最大概率差的均值 | 0.002091 | 0.002926 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.57% | 63.90% |
| 全量 Macro-F1 | 63.27% | 64.35% |

验证集：修复 19 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spare_time_income | 22 | 8 |
| lf_nonscam_operational_task_detail | 139 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 469bcdedd5890d83995a78b3ef075dee22267577bd3f1831c2f23d750c7c8809 | 2ad43361ffc85e6716bca921cc5571d75fd6a99e4a9d3bd0ff410abfd7ee01ae |
| results/lf_votes.csv | 9be3e92436c31b593f0d9b231234bfa5fbf18a7d0af620570135c3cbecc41ef7 | 2b3177c3a75913e5001cddcaf9a3b5479febfaea6fe544200c9cebea7e1d9e16 |
| simple_vote/weak_labels.csv | 306054ab92b60bf7098dd4d26073ca4ae610e8f7b09d748e01c6f75410403a21 | 7c0e42d225478128fd36eb6fa3d063bc9fa13a565640f6a1de28b55012464d16 |

</details>
