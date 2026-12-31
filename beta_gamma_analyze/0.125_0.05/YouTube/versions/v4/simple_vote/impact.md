# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 347 | 38 |
| LF 覆盖 | 1128 → 1171 | 89 → 100 |
| LF 新增 / 丢失覆盖 | 43 / 0 | 11 / 0 |
| 聚合输出 | 1111 → 1151 | 87 → 98 |
| 新增 / 丢失输出 | 43 / 3 | 11 / 0 |
| 预测变化样本 | 46 | 11 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 23 → 28 | 2 → 2 |
| 概率变化样本 | 47 | 11 |
| 最大概率差的均值 | 0.013642 | 0.045833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 71.67% | 80.83% |
| 全量 Macro-F1 | 82.22% | 88.39% |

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
| simple_vote/metrics.json | 48dd2242e2d9c5c5827fa254dc058534612ec9505d8baac30907aec1ccc9e827 | f06d20cf4226d71d634e18b12867152a3ca66cbff74ba4fa50e5f3c7f5a84d3f |
| results/lf_votes.csv | cc3f6285c7477161748a8428fd0fd64a77dcf253a665541602ae6a7bafe8313e | a1caedbc618e1d5311c83bf89e45376d714ba38ca854085caeb9f8686d51e48c |
| simple_vote/weak_labels.csv | 40544b0eb978b59a4b4e8183eb00c9a99f33eceb54a5bbea8154e655614946cd | 7760d7e582b4ed8a66458452916a4b3d2d6a32bc19f13c64cda8153fb904c8d8 |

</details>
