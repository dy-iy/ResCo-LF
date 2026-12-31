# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 306 | 63 |
| LF 覆盖 | 2328 → 2243 | 351 → 338 |
| LF 新增 / 丢失覆盖 | 74 / 159 | 20 / 33 |
| 聚合输出 | 2328 → 2243 | 351 → 338 |
| 新增 / 丢失输出 | 74 / 159 | 20 / 33 |
| 预测变化样本 | 266 | 57 |
| 类别翻转 | 33 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 10 → 5 | 3 → 3 |
| 概率变化样本 | 2238 | 342 |
| 最大概率差的均值 | 0.003673 | 0.005014 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.15% | 13.15% |
| 全量 Macro-F1 | 16.40% | 17.07% |

验证集：修复 19 · 退化 19 · 新增误标 5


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
| Snorkel/metrics.json | 56b82ed69ffe54d74461fb6022730d25b5fc23ddc0e712ee6da2c030899c9e48 | 549cc0d8f107c8d7362bdc34a7d9bef52a76d73961b7558a7d1bc0b281c9c717 |
| results/lf_votes.csv | 6ee9bb2205cde457193f42f367a5dee64d887a36db83c1cc7bb39b9a6d09dc07 | 5d5c5c8937e7e88be801a08c69493a599ffe2e7cbfdd43e07600f96956a3e7a9 |
| Snorkel/weak_labels.csv | f58fabcca7b99e362a1a256d464699a8a95af41351d29a74da378b5c4a7bb15d | f1c801ab81fa76886ebee5793b9bab619c61e999895172a5401d0b2f9528cff6 |

</details>
