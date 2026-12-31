# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2076 | 317 |
| LF 覆盖 | 5292 → 5935 | 776 → 887 |
| LF 新增 / 丢失覆盖 | 643 / 0 | 111 / 0 |
| 聚合输出 | 5173 → 5791 | 761 → 864 |
| 新增 / 丢失输出 | 673 / 55 | 114 / 11 |
| 预测变化样本 | 739 | 125 |
| 类别翻转 | 11 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 176 → 257 | 24 → 39 |
| 概率变化样本 | 775 | 134 |
| 最大概率差的均值 | 0.040377 | 0.048810 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.31% | 42.03% |
| 全量 Macro-F1 | 52.93% | 57.32% |

验证集：修复 95 · 退化 7 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_biz_economy_workforce_lex | 939 | 153 |
| lf_world_crisis_governance_lex | 674 | 99 |
| lf_scitech_nature_archaeology_lex | 197 | 29 |
| lf_biz_question_advice_struct | 177 | 23 |
| lf_biz_career_leadership_lex | 304 | 53 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a9eecd3f0d4503b9b9e08125534fb8606af59de885f73039d392bea0ad8f9e56 | e2a40922cee35c899c9195329a5394c69aaadac2453eece1539ce2e966af8e49 |
| results/lf_votes.csv | 8df40fc5098d0153e85909ca6ffa4ccef8973e3c22239b76504443b582dc11cf | 0f3cb7ab009e68640a966e7706b4417a1e41c835179577af10ea252b15c1c662 |
| simple_vote/weak_labels.csv | fcb63195440fec3b2a2fdf4d60b84edc385f96bbdd873ed20908c00adcee2401 | b86999871d36339419cbf842a124b7d7460fa414261919b68d4342e88e4804db |

</details>
