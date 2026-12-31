# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 615 | 85 |
| LF 覆盖 | 7481 → 7526 | 943 → 952 |
| LF 新增 / 丢失覆盖 | 65 / 20 | 11 / 2 |
| 聚合输出 | 7441 → 7490 | 940 → 951 |
| 新增 / 丢失输出 | 75 / 26 | 13 / 2 |
| 预测变化样本 | 110 | 16 |
| 类别翻转 | 9 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 136 → 141 | 25 → 24 |
| 概率变化样本 | 117 | 17 |
| 最大概率差的均值 | 0.005183 | 0.006145 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 64.33% | 65.03% |
| 全量 Macro-F1 | 67.73% | 71.60% |

验证集：修复 12 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonscam_generic_job_cues | 45 | 7 |
| lf_scam_redirect_or_truncated_pitch | 42 | 6 |
| lf_scam_multi_title_hiring_sprint | 16 | 3 |
| lf_nonscam_degree_or_certification_requirements | 538 | 72 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 7b82d8ea9e15143a7a782a93c7211846ea241757a6b0de1277f5e50f15b9690b | 221e98bdc9db0a94261a7c9d4e12fde1647e0f425ebd752ce5d66d464fd625cb |
| results/lf_votes.csv | 896dec841d97bda6b7492ab2cd4cf5659ce501e6ee5bd9c2c03e29bda1f696b6 | 5dfd0ada1907afc4854350eb313e2f2c5c1a642fa9787aa20e19fdea065cdb30 |
| simple_vote/weak_labels.csv | 8a4c43ccf2c4a55432867efffaf554ef629a448f87fc2044a7dcd75c93822b38 | f188d15536cb6c2aa2f2bd03126773a79f317fdc6f958aee44fa56cb59e23017 |

</details>
