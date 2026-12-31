# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2327 | 300 |
| LF 覆盖 | 5069 → 6209 | 717 → 873 |
| LF 新增 / 丢失覆盖 | 1140 / 0 | 156 / 0 |
| 聚合输出 | 4923 → 5933 | 703 → 837 |
| 新增 / 丢失输出 | 1170 / 160 | 154 / 20 |
| 预测变化样本 | 1330 | 175 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 192 → 419 | 26 → 60 |
| 概率变化样本 | 1414 | 193 |
| 最大概率差的均值 | 0.072946 | 0.068340 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.25% | 39.83% |
| 全量 Macro-F1 | 48.41% | 54.99% |

验证集：修复 117 · 退化 13 · 新增误标 38


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_platform_privacy_lex | 928 | 129 |
| lf_world_foreign_leader | 640 | 80 |
| lf_business_workplace_lex | 524 | 60 |
| lf_world_governance_lex | 291 | 47 |
| lf_world_incident_lex | 94 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e89d74ff0e6948c2eed0874e47941ece60a7713e709c4f8bea78e80c0b39cf18 | 240b0a270276b5d16a4afb4967420ef52d45d0b15f41a6e44e0a4ecfb8350659 |
| results/lf_votes.csv | 31b7edf6f1fba3cc768d746b70bdc59a2c88528bda7e2bf7c3d5f16c72c6eb9f | 590965f0ebaae488aff320b687729e21b33a85bfcd47bb7b7c2a1624f25f30d3 |
| simple_vote/weak_labels.csv | 3bb44249b2b18193604937aad13d72339c62bdfd68e54121cba6d96f3ba6911d | e6904e9334cfcde80f21ac17176c1ccf35231cd9dd1b88a0abf0f29f4547b3d6 |

</details>
