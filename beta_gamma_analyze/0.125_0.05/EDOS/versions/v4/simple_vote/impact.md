# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 306 | 63 |
| LF 覆盖 | 2328 → 2243 | 351 → 338 |
| LF 新增 / 丢失覆盖 | 74 / 159 | 20 / 33 |
| 聚合输出 | 2318 → 2238 | 348 → 335 |
| 新增 / 丢失输出 | 80 / 160 | 20 / 33 |
| 预测变化样本 | 240 | 53 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 10 → 5 | 3 → 3 |
| 概率变化样本 | 240 | 53 |
| 最大概率差的均值 | 0.008571 | 0.013250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.95% | 15.95% |
| 全量 Macro-F1 | 26.78% | 27.39% |

验证集：修复 19 · 退化 19 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 55 | 15 |
| lf_not_sexist_conversational_she | 127 | 22 |
| lf_not_sexist_short_supportive | 62 | 15 |
| lf_sexist_female_stereotype_tropes | 12 | 4 |
| lf_sexist_universal_women_derogation | 51 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | be086e78bf9b6edc932b04a6d11bf0f4fcfbe17ffed50fe8162633f57ef5c374 | d0893a2958c66a57ed244814006a4e92c71126ac71d9b9a27ad14557d020719d |
| results/lf_votes.csv | 6ee9bb2205cde457193f42f367a5dee64d887a36db83c1cc7bb39b9a6d09dc07 | 5d5c5c8937e7e88be801a08c69493a599ffe2e7cbfdd43e07600f96956a3e7a9 |
| simple_vote/weak_labels.csv | 73d4e960397e816fc3e20e488b79366ee71df64b0da70ba063372cd3dd542561 | b50dd14ef27bba61195504c27f302aee1fa00a2fbd1a502766fe14b0ff7831e2 |

</details>
