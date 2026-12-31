# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 296 | 40 |
| LF 覆盖 | 329 → 466 | 41 → 64 |
| LF 新增 / 丢失覆盖 | 137 / 0 | 23 / 0 |
| 聚合输出 | 329 → 466 | 41 → 64 |
| 新增 / 丢失输出 | 137 / 0 | 23 / 0 |
| 预测变化样本 | 138 | 23 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 4 | 0 → 1 |
| 概率变化样本 | 418 | 56 |
| 最大概率差的均值 | 0.034387 | 0.036593 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.46% | 20.00% |
| 全量 Macro-F1 | 23.14% | 32.16% |

验证集：修复 17 · 退化 0 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_firstperson_aversion | 18 | 6 |
| lf_sexist_manliness_policing | 17 | 4 |
| lf_sexist_should_domestic | 27 | 4 |
| lf_nonsexist_no_women_day_tags | 237 | 28 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c03edd57c3a2e3768c744d0c9ecfb1104fd3e4420191e97be93aedbb3e9f942 | 03b9aebde5fe3142827ad13344572ddad0a077239d0297562ab827df831ea2e1 |
| results/lf_votes.csv | 242b027f9d32dfbebb8d6c5ec938d0f9a636921db24b0bae586b6a56e1cfcd68 | be115c110312437c9ace42a4531d73cc998bd105900e3a60312c7705f67c4847 |
| Snorkel/weak_labels.csv | 8a162b4030b25ba3fecae628a84bf6622ced7252c821a5d899fad2acd983df58 | eb447d3baa80c15bb05cfeddf5880ac7a474e7a0606a441435e38c06a9ab54dc |

</details>
