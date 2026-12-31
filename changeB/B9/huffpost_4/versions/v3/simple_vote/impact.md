# v1 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3519 | 495 |
| LF 覆盖 | 3353 → 5697 | 497 → 813 |
| LF 新增 / 丢失覆盖 | 2371 / 27 | 323 / 7 |
| 聚合输出 | 3308 → 5478 | 492 → 777 |
| 新增 / 丢失输出 | 2332 / 162 | 315 / 30 |
| 预测变化样本 | 2498 | 346 |
| 类别翻转 | 4 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 280 | 5 → 47 |
| 概率变化样本 | 2602 | 366 |
| 最大概率差的均值 | 0.142384 | 0.138307 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.21% | 37.14% |
| 全量 Macro-F1 | 35.52% | 50.78% |

验证集：修复 255 · 退化 14 · 新增误标 61


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 18 | 5 |
| lf_sports_play | 35 | 8 |
| lf_tech_platform_and_science | 2208 | 316 |
| lf_business_labor_market_lex | 709 | 96 |
| lf_world_geopolitical_events | 354 | 45 |
| lf_world_authority_unrest | 195 | 33 |
| lf_business_founder_profile | 207 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39fa55bb63e60859e6dbc730686271a8e2258119721ff7f6ce4c77f212c13286 | ee916136fe57b1776e5818338e36dab822e2f79dedb94a6bd38ab1f81ae5b27c |
| results/lf_votes.csv | abba6a6f12b6bef4f240e11b967b8bf92b2002a9cbbf33dd168abd77e656c429 | 36ba7225325c98246a94ef690eb92dac0d87e3c5e56be9836423544250fba749 |
| simple_vote/weak_labels.csv | fc69b44a1c3cd4a651b138661ebbad16a3c6f153cf69139ba024056e0e2ec4ae | e25b2915195010d52f7f3640c83e845ad083ffb8b6e7c8baa273fad328a8ef8b |

</details>
