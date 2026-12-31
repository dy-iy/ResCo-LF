# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1546 | 235 |
| LF 覆盖 | 5706 → 6200 | 827 → 906 |
| LF 新增 / 丢失覆盖 | 494 / 0 | 79 / 0 |
| 聚合输出 | 5545 → 6042 | 811 → 886 |
| 新增 / 丢失输出 | 523 / 26 | 79 / 4 |
| 预测变化样本 | 549 | 83 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 283 → 318 | 35 → 42 |
| 概率变化样本 | 578 | 89 |
| 最大概率差的均值 | 0.029911 | 0.033459 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.83% | 43.69% |
| 全量 Macro-F1 | 55.26% | 58.76% |

验证集：修复 74 · 退化 2 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_result_roster_lex | 879 | 144 |
| lf_world_outbreak_disaster_lex | 206 | 27 |
| lf_business_career_advice_lex | 109 | 13 |
| lf_scitech_discovery_research_lex | 361 | 52 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 82185e1a2296e8ca2ebfecbc705aaedb7625aeefda16036323bdcd6fc5c85cf5 | 58d3b43a8607119f6bc932886ea54141dad7c87d5645fd144ca4249f93c84b71 |
| results/lf_votes.csv | f722615841e7713fb38a798112f46232920e8021c08b778a09c691d921a6df70 | 1d4d173a2d1aa6034afbd6c11b07bb38630e3c5477758dd28e90dd7a7f53caa6 |
| simple_vote/weak_labels.csv | f6859f5467c87a62e786ea595fe875f53d92d5c4548f48c66c1207c77a118489 | 6986a2b1ce7ff6b5f69ebf9395b06e22d156bdd53af17e1adf7414a20d886872 |

</details>
