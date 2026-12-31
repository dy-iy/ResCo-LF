# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2757 | 404 |
| LF 覆盖 | 6256 → 7076 | 903 → 1034 |
| LF 新增 / 丢失覆盖 | 820 / 0 | 131 / 0 |
| 聚合输出 | 6256 → 7076 | 903 → 1034 |
| 新增 / 丢失输出 | 820 / 0 | 131 / 0 |
| 预测变化样本 | 890 | 140 |
| 类别翻转 | 70 | 9 |
| 投票未变但聚合预测变化 | 14 | 2 |
| LF 冲突 | 270 → 576 | 34 → 75 |
| 概率变化样本 | 6809 | 984 |
| 最大概率差的均值 | 0.053632 | 0.055662 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.12% | 48.90% |
| 全量 Macro-F1 | 58.41% | 62.49% |

验证集：修复 95 · 退化 6 · 新增误标 44


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_platform_privacy | 698 | 95 |
| lf_world_public_affairs | 440 | 71 |
| lf_scitech_research_history | 552 | 79 |
| lf_business_work_career | 632 | 99 |
| lf_sports_athlete_media | 556 | 75 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0e8210189e9fbf97e3ece48e0f14c1ed8b58a760bf8a54f56f51ec05bf232d1c | 14b297b78fb1e0596404e1de06fe07698cb7cf5aee282804f8c817dd82211ceb |
| results/lf_votes.csv | aff041112cc29d360f60d8c492f9a0dcf975ea06b771b87d88b1c5fbf3067864 | f502cdd274135d967b26d73fb0b4a4307f7dd0a69269ea01b364c77c8eedc96c |
| Snorkel/weak_labels.csv | 84b6c2428b4bf584e46113bb33a52dad02e5099d6e4d7a2a50f0113e9e7f7066 | 97b9c4a495082a42b8893024a512db8a6f428020593ae3e71efa93a5a3c1de32 |

</details>
