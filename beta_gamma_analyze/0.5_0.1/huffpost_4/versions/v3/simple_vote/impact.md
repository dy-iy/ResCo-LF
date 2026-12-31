# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2563 | 365 |
| LF 覆盖 | 3353 → 5140 | 497 → 749 |
| LF 新增 / 丢失覆盖 | 1787 / 0 | 252 / 0 |
| 聚合输出 | 3308 → 5011 | 492 → 724 |
| 新增 / 丢失输出 | 1768 / 65 | 248 / 16 |
| 预测变化样本 | 1840 | 264 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 189 | 5 → 34 |
| 概率变化样本 | 1902 | 278 |
| 最大概率差的均值 | 0.104740 | 0.106057 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 35.64% |
| 全量 Macro-F1 | 35.52% | 50.17% |

验证集：修复 219 · 退化 6 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_platform_lex | 1008 | 147 |
| lf_business_workforce_lex | 956 | 142 |
| lf_world_security_lex | 517 | 70 |
| lf_business_founder_pattern | 191 | 25 |
| lf_world_authority_pattern | 181 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | 70355d37684c335a2fd8193362dfdfce03cc501229c79854c236c6016a0a3d66 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | be26fc6b0704e57f8f57a3371267cc48cf6188466f156583ccbc8e14038ccc50 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | bdea18a8b86c1c5da812fbc4def18087ad5d00f8232d5182734f168891d94c77 |

</details>
