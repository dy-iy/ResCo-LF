# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2725 | 370 |
| LF 覆盖 | 3353 → 5069 | 497 → 717 |
| LF 新增 / 丢失覆盖 | 1727 / 11 | 223 / 3 |
| 聚合输出 | 3308 → 4923 | 492 → 703 |
| 新增 / 丢失输出 | 1694 / 79 | 223 / 12 |
| 预测变化样本 | 1775 | 237 |
| 类别翻转 | 2 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 192 | 5 → 26 |
| 概率变化样本 | 1854 | 248 |
| 最大概率差的均值 | 0.101884 | 0.095142 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 34.25% |
| 全量 Macro-F1 | 35.52% | 48.41% |

验证集：修复 192 · 退化 5 · 新增误标 33


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 17 | 4 |
| lf_business_enterprise_lex | 1251 | 187 |
| lf_world_crossborder_lex | 561 | 70 |
| lf_tech_science_lex | 908 | 116 |
| lf_world_rights_crisis | 174 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | e89d74ff0e6948c2eed0874e47941ece60a7713e709c4f8bea78e80c0b39cf18 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 31b7edf6f1fba3cc768d746b70bdc59a2c88528bda7e2bf7c3d5f16c72c6eb9f |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | 3bb44249b2b18193604937aad13d72339c62bdfd68e54121cba6d96f3ba6911d |

</details>
