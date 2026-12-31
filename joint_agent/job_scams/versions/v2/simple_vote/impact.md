# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 7193 | 894 |
| LF 覆盖 | 2044 → 7438 | 273 → 941 |
| LF 新增 / 丢失覆盖 | 5497 / 103 | 677 / 9 |
| 聚合输出 | 2044 → 7322 | 273 → 919 |
| 新增 / 丢失输出 | 5382 / 104 | 655 / 9 |
| 预测变化样本 | 5497 | 668 |
| 类别翻转 | 11 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 116 | 0 → 23 |
| 概率变化样本 | 5497 | 669 |
| 最大概率差的均值 | 0.243329 | 0.236189 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.47% | 62.57% |
| 全量 Macro-F1 | 27.10% | 63.27% |

验证集：修复 637 · 退化 9 · 新增误标 22


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_team_responsibilities | 545 | 68 |
| lf_nonscam_generic_job_cues | 7026 | 866 |
| lf_scam_corporate_boilerplate | 28 | 8 |
| lf_scam_multi_title_generic | 27 | 7 |
| lf_scam_generic_admin_duties | 122 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fee6f89edff522febfaab6ed1389f40f539a5c1473261b2d57444759a5264fec | 469bcdedd5890d83995a78b3ef075dee22267577bd3f1831c2f23d750c7c8809 |
| results/lf_votes.csv | 5d50fd87babf3f3c6b5046c062cefc92ab92a3baa25d954d093df7766b2f45a9 | 9be3e92436c31b593f0d9b231234bfa5fbf18a7d0af620570135c3cbecc41ef7 |
| simple_vote/weak_labels.csv | 7dea390c15ab24e37ea865e16b4d652996757734c5ab92d67a2c983c4570bcb3 | 306054ab92b60bf7098dd4d26073ca4ae610e8f7b09d748e01c6f75410403a21 |

</details>
