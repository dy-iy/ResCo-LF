# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 1342 | 181 |
| LF 覆盖 | 2044 → 3072 | 273 → 408 |
| LF 新增 / 丢失覆盖 | 1040 / 12 | 137 / 2 |
| 聚合输出 | 2044 → 3072 | 273 → 408 |
| 新增 / 丢失输出 | 1040 / 12 | 137 / 2 |
| 预测变化样本 | 1053 | 139 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 74 | 0 → 13 |
| 概率变化样本 | 3081 | 410 |
| 最大概率差的均值 | 0.007068 | 0.007606 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.61% | 27.39% |
| 全量 Macro-F1 | 27.54% | 33.42% |

验证集：修复 127 · 退化 2 · 新增误标 10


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
| Snorkel/metrics.json | 44760ed4928ced799b145cc98f9c361159d6e78f0637f5faf45ec42d465485c7 | 4993b767b5dbf7dccc2fd196ae80f8ab3702ac9ae31db273b98744d874d8bad8 |
| results/lf_votes.csv | 5d50fd87babf3f3c6b5046c062cefc92ab92a3baa25d954d093df7766b2f45a9 | 65b10f01fe1fb7e4c4ad852338a9e54f281a7e278d004ed64e92a4e42de2638f |
| Snorkel/weak_labels.csv | 3f82d4c58d294eade978af4bbe7a30e740ce5cb1891460e11a41495d882d35ae | 504eab1717644d90afbe6cb81fb2f9ffd6c79b88123f226c3734296df9e45eb5 |

</details>
