# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2693 | 388 |
| LF 覆盖 | 6103 → 6995 | 884 → 1018 |
| LF 新增 / 丢失覆盖 | 903 / 11 | 137 / 3 |
| 聚合输出 | 6103 → 6995 | 884 → 1018 |
| 新增 / 丢失输出 | 903 / 11 | 137 / 3 |
| 预测变化样本 | 1090 | 165 |
| 类别翻转 | 176 | 25 |
| 投票未变但聚合预测变化 | 12 | 1 |
| LF 冲突 | 221 → 344 | 37 → 45 |
| 概率变化样本 | 7001 | 1021 |
| 最大概率差的均值 | 0.082084 | 0.085055 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.67% | 48.74% |
| 全量 Macro-F1 | 57.12% | 63.03% |

验证集：修复 128 · 退化 15 · 新增误标 33


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_companies | 78 | 19 |
| lf_world_country_incident_lex | 766 | 106 |
| lf_business_broad_lexicon | 1457 | 198 |
| lf_sports_media_highlight | 279 | 46 |
| lf_science_earth_history | 141 | 22 |
| lf_business_career_networking | 32 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 25da334f23a0e1e8c33968c868e9cdb956f4da0a0e12a1868708c6a6735cb124 | decc6d4b7658a9fe403f04a71b4724d1a70d725a63c21b403f8ab639edfb0164 |
| results/lf_votes.csv | aaf4b9a44932b5f7111bce807fe1c71e0367057215707d3d343d4494df3a64ab | 936cb36a691d7cf8354ece3a0c3c3295174f8115df0d889f5722e73b9ac429a4 |
| Snorkel/weak_labels.csv | 2037a655a0f38307f7f052736b4a64511afc12783afa1b56cf0f46861a0adbff | 92462b1b27bf3d609720bb1f60bf8afcf5ae9555af0583a5f27a0f47b0b9d642 |

</details>
