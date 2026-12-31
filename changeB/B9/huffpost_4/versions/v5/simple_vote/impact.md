# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2693 | 388 |
| LF 覆盖 | 6103 → 6995 | 884 → 1018 |
| LF 新增 / 丢失覆盖 | 903 / 11 | 137 / 3 |
| 聚合输出 | 5954 → 6785 | 858 → 992 |
| 新增 / 丢失输出 | 961 / 130 | 150 / 16 |
| 预测变化样本 | 1091 | 166 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 221 → 344 | 37 → 45 |
| 概率变化样本 | 1180 | 177 |
| 最大概率差的均值 | 0.059589 | 0.062981 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.98% | 48.20% |
| 全量 Macro-F1 | 56.70% | 62.88% |

验证集：修复 124 · 退化 8 · 新增误标 26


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
| simple_vote/metrics.json | 8abe4a79eb94709736441e5dec31ec20fd3f14f9b42cd0889b560486547dc013 | 9dd6beb1265862f03b69fdeb76e7cac4595068e81508ee73d3f668eeee4c01df |
| results/lf_votes.csv | aaf4b9a44932b5f7111bce807fe1c71e0367057215707d3d343d4494df3a64ab | 936cb36a691d7cf8354ece3a0c3c3295174f8115df0d889f5722e73b9ac429a4 |
| simple_vote/weak_labels.csv | be4441ddb2daf15c1f26511bf6334a268d3d91b78bad26f9635e219f846b0304 | 279bf514712443db9f08ec4fdc35d89123489f5d711bf37ef71264aafa6d1732 |

</details>
