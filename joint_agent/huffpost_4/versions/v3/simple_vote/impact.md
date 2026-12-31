# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2465 | 371 |
| LF 覆盖 | 5136 → 6256 | 735 → 903 |
| LF 新增 / 丢失覆盖 | 1120 / 0 | 168 / 0 |
| 聚合输出 | 5019 → 6085 | 721 → 879 |
| 新增 / 丢失输出 | 1137 / 71 | 169 / 11 |
| 预测变化样本 | 1209 | 180 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 167 → 270 | 21 → 34 |
| 概率变化样本 | 1259 | 188 |
| 最大概率差的均值 | 0.067435 | 0.070719 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.80% | 43.42% |
| 全量 Macro-F1 | 50.58% | 58.01% |

验证集：修复 148 · 退化 6 · 新增误标 21


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_teams_athletes | 1191 | 165 |
| lf_world_crisis_authority_general | 305 | 53 |
| lf_tech_digital_social | 251 | 31 |
| lf_business_workplace_growth | 574 | 99 |
| lf_world_geopolitics_rights | 227 | 34 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb211a0fb1a2963b3becb7320fce1eed7b3f246cf51c46ad80e11b7f30a9cf0b | 1c9482bca38ccbebf4f0466344cd0460e4035e7767383102eed2707570bbb11a |
| results/lf_votes.csv | e70bf18fc5276915edce8b5fa9cb4fb437073ab15898e467b60f061e862b860b | aff041112cc29d360f60d8c492f9a0dcf975ea06b771b87d88b1c5fbf3067864 |
| simple_vote/weak_labels.csv | 5c34022d9ea6520875b02cd5b1da2e3d5beaa43deea69e88bcb063a1c9ef2820 | ea03eb2fb1565be20f6510e71e5b42fa6f4eaa3a086676ea9dab2ba1ce04556a |

</details>
