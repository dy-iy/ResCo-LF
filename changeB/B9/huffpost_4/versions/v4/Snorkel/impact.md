# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1977 | 299 |
| LF 覆盖 | 5697 → 6103 | 813 → 884 |
| LF 新增 / 丢失覆盖 | 617 / 211 | 98 / 27 |
| 聚合输出 | 5697 → 6103 | 813 → 884 |
| 新增 / 丢失输出 | 617 / 211 | 98 / 27 |
| 预测变化样本 | 914 | 139 |
| 类别翻转 | 86 | 14 |
| 投票未变但聚合预测变化 | 17 | 2 |
| LF 冲突 | 280 → 221 | 47 → 37 |
| 概率变化样本 | 6314 | 911 |
| 最大概率差的均值 | 0.085075 | 0.086653 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.27% | 42.67% |
| 全量 Macro-F1 | 51.60% | 57.12% |

验证集：修复 100 · 退化 18 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_platform_and_science | 353 | 50 |
| lf_world_authority_unrest | 26 | 7 |
| lf_sports_star_highlight | 651 | 95 |
| lf_world_incident_authority | 231 | 40 |
| lf_world_leaders_diplomacy | 203 | 30 |
| lf_business_consumer_market | 500 | 72 |
| lf_business_workplace_advice | 94 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2b896df9d25bfe8e59de0e21916c6de3b331aed3fbdd426887097e9bd695086b | 25da334f23a0e1e8c33968c868e9cdb956f4da0a0e12a1868708c6a6735cb124 |
| results/lf_votes.csv | 36ba7225325c98246a94ef690eb92dac0d87e3c5e56be9836423544250fba749 | aaf4b9a44932b5f7111bce807fe1c71e0367057215707d3d343d4494df3a64ab |
| Snorkel/weak_labels.csv | 7f2f79be823593875472ccb9db807e8335fcb527919940bded4c47a11bd9e649 | 2037a655a0f38307f7f052736b4a64511afc12783afa1b56cf0f46861a0adbff |

</details>
