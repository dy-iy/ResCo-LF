# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1573 | 262 |
| LF 覆盖 | 4818 → 5287 | 706 → 779 |
| LF 新增 / 丢失覆盖 | 528 / 59 | 83 / 10 |
| 聚合输出 | 4818 → 5287 | 706 → 779 |
| 新增 / 丢失输出 | 528 / 59 | 83 / 10 |
| 预测变化样本 | 673 | 112 |
| 类别翻转 | 86 | 19 |
| 投票未变但聚合预测变化 | 23 | 3 |
| LF 冲突 | 174 → 231 | 27 → 43 |
| 概率变化样本 | 5346 | 789 |
| 最大概率差的均值 | 0.061117 | 0.067384 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.71% | 37.31% |
| 全量 Macro-F1 | 48.54% | 52.94% |

验证集：修复 82 · 退化 15 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_market_consumer | 173 | 35 |
| lf_world_foreign_authority_incident | 662 | 106 |
| lf_tech_software_data_lex | 452 | 77 |
| lf_business_labor_work_lex | 208 | 39 |
| lf_business_personal_finance_lex | 119 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 992e0304d2054bc207656afe519cb4b03901b17d60a631e7007d1a0a42b16e47 | 64aa715c23a3d78d3bb25d5ac2362ea88b4fa41e588259c2020c95575cf685c9 |
| results/lf_votes.csv | 38d1c62aa0bd215b4c5f6f9da817d6c9c48e2a31c61590aa69cb008a83a831b4 | 067d1bd499a1d0c5976b1ce947c8c058f28c7879391f4cc61f7df36ae0b3a2a1 |
| Snorkel/weak_labels.csv | 549d9ae86c94292ab64c54642ee3e2fed4dadc125d0c395c61260cb601724213 | 940d345b9742fccf2531b0c78a6d25582320fc6d7c5a2f91ab5eafe28555956b |

</details>
