# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2820 | 386 |
| LF 覆盖 | 3353 → 5347 | 497 → 757 |
| LF 新增 / 丢失覆盖 | 1994 / 0 | 260 / 0 |
| 聚合输出 | 3308 → 5192 | 492 → 738 |
| 新增 / 丢失输出 | 1973 / 89 | 259 / 13 |
| 预测变化样本 | 2073 | 275 |
| 类别翻转 | 11 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 212 | 5 → 29 |
| 概率变化样本 | 2127 | 281 |
| 最大概率差的均值 | 0.117914 | 0.108427 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 36.12% |
| 全量 Macro-F1 | 35.52% | 50.30% |

验证集：修复 228 · 退化 6 · 新增误标 34


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_workplace_lex | 955 | 132 |
| lf_world_crisis_authorities | 367 | 52 |
| lf_science_biology_ancient | 1140 | 147 |
| lf_world_korea_security | 122 | 20 |
| lf_business_banking_regulation | 773 | 111 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | d3826daaf367287120c270aa540e249bc69f7b9a8525994f868fd86444106bd5 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | da880fa783467f15ef2cf55f06917fc5d1f938796271e391ce1b65f6c44d24b4 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | ea608bbaedce1d6eb0c39346345f648e34446db51f7a89bf73d702381dc704f0 |

</details>
