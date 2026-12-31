# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1480 | 232 |
| LF 覆盖 | 5287 → 5579 | 779 → 836 |
| LF 新增 / 丢失覆盖 | 383 / 91 | 69 / 12 |
| 聚合输出 | 5126 → 5436 | 753 → 816 |
| 新增 / 丢失输出 | 435 / 125 | 79 / 16 |
| 预测变化样本 | 564 | 95 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 231 → 252 | 43 → 36 |
| 概率变化样本 | 607 | 101 |
| 最大概率差的均值 | 0.030403 | 0.035955 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.66% | 39.88% |
| 全量 Macro-F1 | 52.55% | 56.27% |

验证集：修复 65 · 退化 5 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 67 | 11 |
| lf_tech_internet_platform | 564 | 84 |
| lf_world_foreign_governance_lex | 622 | 97 |
| lf_business_career_question_struct | 79 | 16 |
| lf_business_corporate_action_lex | 203 | 36 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c028d1782451c4529e7c1b106a1e184eb18619bf78a22d80e301f7aae08e0c9d | b7c26a992290550e19b4f74aa92caf1b45eed934572b6c60357c885289e639d8 |
| results/lf_votes.csv | 067d1bd499a1d0c5976b1ce947c8c058f28c7879391f4cc61f7df36ae0b3a2a1 | bfdabe8722dc3ef25fbd09fe9a758b4732f2f88e3fa6b17ee163f8541bbea5f8 |
| simple_vote/weak_labels.csv | ef1f93e1da0b062dad5d731b3516ac032a29cbf28d19c39e4b08bc6b32fb5bd7 | 45c44b7f7f967012ba8853fca2b383fc14d3d4ac460faad30d6c03aa826bdd6e |

</details>
