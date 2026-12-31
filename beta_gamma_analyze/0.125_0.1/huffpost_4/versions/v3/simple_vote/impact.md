# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2615 | 347 |
| LF 覆盖 | 3353 → 5073 | 497 → 727 |
| LF 新增 / 丢失覆盖 | 1720 / 0 | 230 / 0 |
| 聚合输出 | 3308 → 4921 | 492 → 711 |
| 新增 / 丢失输出 | 1696 / 83 | 229 / 10 |
| 预测变化样本 | 1779 | 239 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 195 | 5 → 20 |
| 概率变化样本 | 1843 | 244 |
| 最大概率差的均值 | 0.101359 | 0.095008 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 35.05% |
| 全量 Macro-F1 | 35.52% | 50.48% |

验证集：修复 207 · 退化 5 · 新增误标 22


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_geopol_lex | 749 | 104 |
| lf_scitech_science_tech_lex | 860 | 106 |
| lf_business_commerce_lex | 794 | 100 |
| lf_business_workforce_lex | 207 | 36 |
| lf_world_protest_rights | 114 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | 7ff4681a737759836193f5f68f370b74ab338fba1809b2fd79c3188bcd9a8f87 |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | e16cdad1480b3831c3f2de0dcad2ab6d606e39dda86c9cbb7211b6f34ce150bc |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | 6703e9b6454ff7cb976a450493c20ec65026b23de82533e9576db8a78a2f363c |

</details>
