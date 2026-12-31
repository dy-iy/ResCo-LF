# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3007 | 454 |
| LF 覆盖 | 2243 → 4494 | 338 → 683 |
| LF 新增 / 丢失覆盖 | 2251 / 0 | 345 / 0 |
| 聚合输出 | 2238 → 4427 | 335 → 668 |
| 新增 / 丢失输出 | 2234 / 45 | 337 / 4 |
| 预测变化样本 | 2279 | 341 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 91 | 3 → 16 |
| 概率变化样本 | 2295 | 342 |
| 最大概率差的均值 | 0.081549 | 0.085417 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.95% | 29.75% |
| 全量 Macro-F1 | 27.39% | 41.30% |

验证集：修复 280 · 退化 4 · 新增误标 57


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
| simple_vote/metrics.json | d0893a2958c66a57ed244814006a4e92c71126ac71d9b9a27ad14557d020719d | bf468f323ea1ed2a983747be0cf2836a3c75e5c54af436336f3d311e85071eab |
| results/lf_votes.csv | 5d5c5c8937e7e88be801a08c69493a599ffe2e7cbfdd43e07600f96956a3e7a9 | 484f5bd59d782ea4ed81d0966c877e1bac3c8f8a4b9f96352b4e67b842c6f3b0 |
| simple_vote/weak_labels.csv | b50dd14ef27bba61195504c27f302aee1fa00a2fbd1a502766fe14b0ff7831e2 | 530c5076e4b77bfabd4085cfd1cb748b383507f1922f49c3cfeb1bf1bd377bda |

</details>
