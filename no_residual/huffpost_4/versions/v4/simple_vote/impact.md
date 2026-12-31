# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1573 | 262 |
| LF 覆盖 | 4818 → 5287 | 706 → 779 |
| LF 新增 / 丢失覆盖 | 528 / 59 | 83 / 10 |
| 聚合输出 | 4682 → 5126 | 686 → 753 |
| 新增 / 丢失输出 | 562 / 118 | 88 / 21 |
| 预测变化样本 | 680 | 112 |
| 类别翻转 | 0 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 174 → 231 | 27 → 43 |
| 概率变化样本 | 724 | 121 |
| 最大概率差的均值 | 0.037420 | 0.043612 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.12% | 36.66% |
| 全量 Macro-F1 | 48.05% | 52.55% |

验证集：修复 79 · 退化 13 · 新增误标 12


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
| simple_vote/metrics.json | 1c63bbe4705f06192f225cdedc311db3e3c982e8e4244ebe27f04b30eb71c5fe | c028d1782451c4529e7c1b106a1e184eb18619bf78a22d80e301f7aae08e0c9d |
| results/lf_votes.csv | 38d1c62aa0bd215b4c5f6f9da817d6c9c48e2a31c61590aa69cb008a83a831b4 | 067d1bd499a1d0c5976b1ce947c8c058f28c7879391f4cc61f7df36ae0b3a2a1 |
| simple_vote/weak_labels.csv | 4d9f25aa3f0336c06fe9fd82da736fe3daa665ad3fb3bfbe820424d4e0bfabf1 | ef1f93e1da0b062dad5d731b3516ac032a29cbf28d19c39e4b08bc6b32fb5bd7 |

</details>
