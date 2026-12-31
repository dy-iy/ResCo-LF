# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1480 | 232 |
| LF 覆盖 | 5287 → 5579 | 779 → 836 |
| LF 新增 / 丢失覆盖 | 383 / 91 | 69 / 12 |
| 聚合输出 | 5287 → 5579 | 779 → 836 |
| 新增 / 丢失输出 | 383 / 91 | 69 / 12 |
| 预测变化样本 | 568 | 91 |
| 类别翻转 | 94 | 10 |
| 投票未变但聚合预测变化 | 32 | 6 |
| LF 冲突 | 231 → 252 | 43 → 36 |
| 概率变化样本 | 5651 | 846 |
| 最大概率差的均值 | 0.048962 | 0.052727 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.31% | 39.88% |
| 全量 Macro-F1 | 52.94% | 55.87% |

验证集：修复 61 · 退化 13 · 新增误标 18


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
| Snorkel/metrics.json | 64aa715c23a3d78d3bb25d5ac2362ea88b4fa41e588259c2020c95575cf685c9 | 577da8ae8d364db6cb2dd41a56bcce4eec0ffdff01aa2ebbc8bdee290bfcdf0e |
| results/lf_votes.csv | 067d1bd499a1d0c5976b1ce947c8c058f28c7879391f4cc61f7df36ae0b3a2a1 | bfdabe8722dc3ef25fbd09fe9a758b4732f2f88e3fa6b17ee163f8541bbea5f8 |
| Snorkel/weak_labels.csv | 940d345b9742fccf2531b0c78a6d25582320fc6d7c5a2f91ab5eafe28555956b | d31d53b37a02f183f7fcf139646fdba31ceeb369925c8221f734a42fccd1cab9 |

</details>
