# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1997 | 306 |
| LF 覆盖 | 3353 → 4691 | 497 → 704 |
| LF 新增 / 丢失覆盖 | 1338 / 0 | 207 / 0 |
| 聚合输出 | 3308 → 4553 | 492 → 688 |
| 新增 / 丢失输出 | 1315 / 70 | 205 / 9 |
| 预测变化样本 | 1385 | 214 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 174 | 5 → 26 |
| 概率变化样本 | 1442 | 226 |
| 最大概率差的均值 | 0.078801 | 0.085928 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 33.66% |
| 全量 Macro-F1 | 35.52% | 47.88% |

验证集：修复 180 · 退化 4 · 新增误标 25


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_enterprise | 696 | 109 |
| lf_scitech_digital_tech | 680 | 108 |
| lf_world_civil_unrest | 139 | 25 |
| lf_world_geopolitics | 171 | 25 |
| lf_scitech_science_body | 412 | 55 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | c8de12946d78702c00f8725d346324b56971306d40545c7988fe002ee9e5fe32 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 64a918bce4d96f77dfdb1ba18f35d7432d5490aa31abee0bf156d62bdac3ab61 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | 114540d87b98bff61842f55fd0cac20caad0bd39e5d04348a3cc39288547b413 |

</details>
