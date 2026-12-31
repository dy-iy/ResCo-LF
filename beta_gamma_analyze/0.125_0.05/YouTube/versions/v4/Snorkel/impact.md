# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 347 | 38 |
| LF 覆盖 | 1128 → 1171 | 89 → 100 |
| LF 新增 / 丢失覆盖 | 43 / 0 | 11 / 0 |
| 聚合输出 | 1128 → 1171 | 89 → 100 |
| 新增 / 丢失输出 | 43 / 0 | 11 / 0 |
| 预测变化样本 | 47 | 11 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 23 → 28 | 2 → 2 |
| 概率变化样本 | 1054 | 82 |
| 最大概率差的均值 | 0.036656 | 0.062222 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.83% | 80.00% |
| 全量 Macro-F1 | 80.41% | 86.65% |

验证集：修复 11 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 7 | 1 |
| lf_check_out_girl_search_spam | 108 | 7 |
| lf_music_reflection_lexicon_ham | 217 | 26 |
| lf_survey_income_claim_spam | 23 | 4 |
| lf_secret_bait_link_spam | 5 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bbc6d3b9a1ecdef622f7bc778287ce7c1360178a4e5d13c07399136b8b7095db | 447bf54464106b5c152da518b32159c8d55a32040f7b60e51cea4c8318c5d582 |
| results/lf_votes.csv | cc3f6285c7477161748a8428fd0fd64a77dcf253a665541602ae6a7bafe8313e | a1caedbc618e1d5311c83bf89e45376d714ba38ca854085caeb9f8686d51e48c |
| Snorkel/weak_labels.csv | 355a8f819a840bbd3033f63fbf6106a80c643d76a9530efaac37cbe691f077da | 3eb2ec14bf9ef21e8e89915fe3bc3e5603b096cedb46dc9c998e42fc5306bab4 |

</details>
