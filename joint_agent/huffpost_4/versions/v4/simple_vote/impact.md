# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2757 | 404 |
| LF 覆盖 | 6256 → 7076 | 903 → 1034 |
| LF 新增 / 丢失覆盖 | 820 / 0 | 131 / 0 |
| 聚合输出 | 6085 → 6765 | 879 → 993 |
| 新增 / 丢失输出 | 862 / 182 | 140 / 26 |
| 预测变化样本 | 1046 | 166 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 270 → 576 | 34 → 75 |
| 概率变化样本 | 1213 | 186 |
| 最大概率差的均值 | 0.057254 | 0.062704 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.42% | 47.67% |
| 全量 Macro-F1 | 58.01% | 61.89% |

验证集：修复 98 · 退化 19 · 新增误标 42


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
| simple_vote/metrics.json | 1c9482bca38ccbebf4f0466344cd0460e4035e7767383102eed2707570bbb11a | 22e3a7827cb7502c078948071fc66ca9ea6bb1599b979604914cee77b0f45e78 |
| results/lf_votes.csv | aff041112cc29d360f60d8c492f9a0dcf975ea06b771b87d88b1c5fbf3067864 | f502cdd274135d967b26d73fb0b4a4307f7dd0a69269ea01b364c77c8eedc96c |
| simple_vote/weak_labels.csv | ea03eb2fb1565be20f6510e71e5b42fa6f4eaa3a086676ea9dab2ba1ce04556a | 6e8db4fa83b2fd4469dcd714230b90078f3c7087735250141487c23bf2708dda |

</details>
