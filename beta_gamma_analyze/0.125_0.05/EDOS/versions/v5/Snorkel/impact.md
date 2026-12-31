# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3007 | 454 |
| LF 覆盖 | 2243 → 4494 | 338 → 683 |
| LF 新增 / 丢失覆盖 | 2251 / 0 | 345 / 0 |
| 聚合输出 | 2243 → 4494 | 338 → 683 |
| 新增 / 丢失输出 | 2251 / 0 | 345 / 0 |
| 预测变化样本 | 2538 | 385 |
| 类别翻转 | 287 | 40 |
| 投票未变但聚合预测变化 | 191 | 31 |
| LF 冲突 | 5 → 91 | 3 → 16 |
| 概率变化样本 | 4486 | 682 |
| 最大概率差的均值 | 0.042491 | 0.044298 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.15% | 29.40% |
| 全量 Macro-F1 | 17.07% | 37.52% |

验证集：修复 326 · 退化 1 · 新增误标 59


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_question_gender_neutral | 1941 | 281 |
| lf_sexist_slur_relationship_context | 217 | 29 |
| lf_not_sexist_civil_discussion_markers | 742 | 114 |
| lf_sexist_women_generic_negative | 147 | 24 |
| lf_sexist_gender_comparative_putdown | 106 | 29 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 549cc0d8f107c8d7362bdc34a7d9bef52a76d73961b7558a7d1bc0b281c9c717 | ab7ad780402fd60a9426804bf903e1efbbe35930f98e364585de5c00e3bc3ba6 |
| results/lf_votes.csv | 5d5c5c8937e7e88be801a08c69493a599ffe2e7cbfdd43e07600f96956a3e7a9 | 484f5bd59d782ea4ed81d0966c877e1bac3c8f8a4b9f96352b4e67b842c6f3b0 |
| Snorkel/weak_labels.csv | f1c801ab81fa76886ebee5793b9bab619c61e999895172a5401d0b2f9528cff6 | ded1e19421b366517818b310b4ff4157f8c14712e9b36373d6f3022d7ef3a306 |

</details>
