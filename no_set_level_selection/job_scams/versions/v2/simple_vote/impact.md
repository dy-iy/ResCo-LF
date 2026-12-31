# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 1342 | 181 |
| LF 覆盖 | 2044 → 3072 | 273 → 408 |
| LF 新增 / 丢失覆盖 | 1040 / 12 | 137 / 2 |
| 聚合输出 | 2044 → 3000 | 273 → 395 |
| 新增 / 丢失输出 | 1000 / 44 | 131 / 9 |
| 预测变化样本 | 1050 | 141 |
| 类别翻转 | 6 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 74 | 0 → 13 |
| 概率变化样本 | 1051 | 141 |
| 最大概率差的均值 | 0.046651 | 0.049860 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.47% | 26.26% |
| 全量 Macro-F1 | 27.10% | 39.60% |

验证集：修复 117 · 退化 6 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_team_responsibilities | 26 | 6 |
| lf_scam_corp_overview_lex | 187 | 21 |
| lf_scam_clerical_generic_lex | 34 | 13 |
| lf_non_scam_team_culture_lex | 1113 | 146 |
| lf_scam_slash_title_typo | 37 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fee6f89edff522febfaab6ed1389f40f539a5c1473261b2d57444759a5264fec | 2ddefeff3bc1bb2d65cfde383f24df365e5b19beb4f8b726f90be63fa0931022 |
| results/lf_votes.csv | 5d50fd87babf3f3c6b5046c062cefc92ab92a3baa25d954d093df7766b2f45a9 | 65b10f01fe1fb7e4c4ad852338a9e54f281a7e278d004ed64e92a4e42de2638f |
| simple_vote/weak_labels.csv | 7dea390c15ab24e37ea865e16b4d652996757734c5ab92d67a2c983c4570bcb3 | 11741af8358793bb5de5843ab70232335173a1afbf8bf71fcfda202f115b137b |

</details>
