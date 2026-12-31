# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2737 | 375 |
| LF 覆盖 | 3353 → 5136 | 497 → 735 |
| LF 新增 / 丢失覆盖 | 1783 / 0 | 238 / 0 |
| 聚合输出 | 3308 → 5019 | 492 → 721 |
| 新增 / 丢失输出 | 1775 / 64 | 238 / 9 |
| 预测变化样本 | 1844 | 248 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 167 | 5 → 21 |
| 概率变化样本 | 1893 | 254 |
| 最大概率差的均值 | 0.105098 | 0.098944 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 35.80% |
| 全量 Macro-F1 | 35.52% | 50.58% |

验证集：修复 218 · 退化 2 · 新增误标 21


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_enterprise_work | 1041 | 151 |
| lf_world_conflict_authority | 440 | 59 |
| lf_scitech_science_research | 882 | 114 |
| lf_world_leader_geopolitics | 273 | 42 |
| lf_business_finance_economy | 459 | 68 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | cb211a0fb1a2963b3becb7320fce1eed7b3f246cf51c46ad80e11b7f30a9cf0b |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | e70bf18fc5276915edce8b5fa9cb4fb437073ab15898e467b60f061e862b860b |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | 5c34022d9ea6520875b02cd5b1da2e3d5beaa43deea69e88bcb063a1c9ef2820 |

</details>
