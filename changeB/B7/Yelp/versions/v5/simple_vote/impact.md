# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 14356 | 1862 |
| LF 覆盖 | 20602 → 23317 | 2696 → 3033 |
| LF 新增 / 丢失覆盖 | 2726 / 11 | 338 / 1 |
| 聚合输出 | 20010 → 22283 | 2619 → 2910 |
| 新增 / 丢失输出 | 2941 / 668 | 363 / 72 |
| 预测变化样本 | 3611 | 435 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1338 → 2716 | 180 → 338 |
| 概率变化样本 | 4727 | 579 |
| 最大概率差的均值 | 0.062762 | 0.060695 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.89% | 67.95% |
| 全量 Macro-F1 | 74.16% | 76.14% |

验证集：修复 240 · 退化 48 · 新增误标 123


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_food_quality_balance | 269 | 31 |
| lf_pos_contrast_praise_tail_balance | 11707 | 1550 |
| lf_neg_dissatisfied_verdict_balance | 1503 | 196 |
| lf_neg_owner_attitude_tail_lex | 1207 | 145 |
| lf_neg_deterioration_pattern | 526 | 51 |
| lf_pos_defend_praise_pattern | 584 | 106 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 45c1a32ed238a3763dd1a717adbadfdcd82d0762525c1b51abc3577f3db50729 | 8eddabc671a471823d3e94c164132cab5bcd815340dd2d0e4f1368d466ed3fa2 |
| results/lf_votes.csv | 57978f5fba07af2bfc90f173b73b92d0d3812350f03dee3d6ed79cd346d1fef1 | 60f9c4d588720eddad3299ef4a4e7bbc3365d171fdb82452adaf72ed75345941 |
| simple_vote/weak_labels.csv | bab6dd5c4cf7c881aa2e30ebdb221a9f1c070ab10f509e5dd4244c3a92f49e0e | 9c5b72985ab4d9d91f056710813715c49d07ea3453f8bb130dbb86201d1fb3aa |

</details>
