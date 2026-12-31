# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 78 | 18 |
| LF 覆盖 | 644 → 683 | 87 → 101 |
| LF 新增 / 丢失覆盖 | 39 / 0 | 14 / 0 |
| 聚合输出 | 644 → 683 | 87 → 101 |
| 新增 / 丢失输出 | 39 / 0 | 14 / 0 |
| 预测变化样本 | 39 | 14 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 9 | 0 → 0 |
| 概率变化样本 | 647 | 95 |
| 最大概率差的均值 | 0.013371 | 0.025240 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.54% | 31.54% |
| 全量 Macro-F1 | 39.55% | 45.37% |

验证集：修复 13 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_girl_stereotype | 12 | 5 |
| lf_new_sexist_negative_eval_women | 9 | 2 |
| lf_new_sexist_gender_role_policing | 8 | 2 |
| lf_new_nonsexist_adaywithoutwomen | 50 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 773a0962a0062deaa42250efb9032e499cec22c2d0633faa2546cff1de9ef8e9 | 2242b05cc567d2558782e9636b6d045d2bfbbf2e2134e73470bd9a2fc0ecf7da |
| results/lf_votes.csv | 250f9d2731fdc9b3a4421c435790bc97db0d21e2ad6a72990289260695285684 | 6035dc471ca641a30d1f176e84757737d5fa8c4d5fada134edc105ec2e7ffb6d |
| Snorkel/weak_labels.csv | 2d3576d2816f9050ab4ce647c09580da72ff5e14f5288317dce4df3424537bac | db35cb261ca3d7cb6d6ed48bfe1f5a5f307233078f896582fef4d99bbeda458f |

</details>
